"""Step-wise LLM planner for methods B and C of the pilot.

For every step the planner sends the scenario, the steps done so far and a compact
description of the current screen to the model, which answers with ONE next Test IR
step (or "done"). The step is then handled according to the method:

* C (proposed): the locator is validated against the snapshot of the current screen;
  an absent, ambiguous or non-actionable locator goes back to the model with a
  deterministic diagnostic -- the initial attempt plus at most ``max_repairs`` repairs.
  If no attempt is valid, generation stops and the scenario is reported as unresolved.
* B (ablation): the same step-wise loop and the same access to intermediate screens,
  but no diagnostics and no repair. If an action cannot be performed because its
  locator does not identify exactly one element, generation stops.

Actions (tap, replace_text, back) are performed on the device so that the next step is
planned on the screen the scenario really leads to. Assertions are recorded, never
executed during generation. Repairs never change the expected value of an assertion.
"""
from dataclasses import asdict, dataclass, field
import json
import time
from typing import Any, Dict, List, Optional

from . import llm
from .device import Device, Snapshot
from .ir import IRError, Step, TestIR
from .locator import Locator, LocatorError, diagnose, resolve
from .validator import IndexedValidator

MAX_TEXT = 80
# Screen description format: 1 = pre-registered pilot, 2 = post-hoc fix (full class names).
SCREEN_FORMAT = 1

IR_GUIDE = """Test IR step format (JSON):
  {"say": "<scenario sentence this step implements>", "type": "<type>", "target": <locator>, "value": "<string>"}
Step types:
  tap             -- tap the target element (target required)
  replace_text    -- replace the content of an editable target with "value" (target and value required)
  assert_visible  -- check that the target element is shown (target required)
  assert_text     -- check that the target element's text equals "value" (target and value required)
  back            -- press the system Back button (no target, no value)
Locator (all given constraints must hold; exact, case-sensitive match on full values):
  {"text": "...", "content_desc": "...", "resource_id": "...", "class_name": "...",
   "clickable": true, "has_descendant": {<locator without has_descendant>}}
  "has_descendant" selects an element that CONTAINS a matching element anywhere inside it.
  Use {"clickable": true, "has_descendant": {"text": "Label"}} to tap a row or button whose
  label is shown by a child element. A locator must match exactly ONE element on the screen.
Rules:
  - Use only attribute values that appear on the current screen, copied exactly. Values
    shortened with "…" in the screen description must not be used as exact values.
  - Every expected result of the scenario must become an assertion step; never weaken or
    drop an expected result, and never change an expected value to match the screen.
  - An assertion about a screen must be made when that screen is shown.
"""


def describe_screen(nodes) -> str:
    """Compact, indented description of the elements a test can refer to."""
    keep = set()
    for node in nodes:
        if node.text or node.content_desc or node.resource_id or node.clickable \
                or node.class_name.endswith("EditText"):
            keep.add(node.index)
    lines = []
    for node in nodes:
        if node.index not in keep:
            continue
        depth = 0
        parent = node.parent
        while parent is not None:
            if parent in keep:
                depth += 1
            parent = nodes[parent].parent
        if SCREEN_FORMAT == 1:  # pre-registered pilot format (short class name as a label)
            parts = ["[{}] {}".format(node.index, node.class_name.rsplit(".", 1)[-1])]
        else:  # v2 (post-hoc): full class name written as the locator field it can be used in
            parts = ["[{}] class_name={}".format(node.index, json.dumps(node.class_name))]
        if node.resource_id:
            parts.append('resource_id="{}"'.format(node.resource_id))
        if node.text:
            parts.append("text={}".format(_quoted(node.text)))
        if node.content_desc:
            parts.append("content_desc={}".format(_quoted(node.content_desc)))
        if node.clickable:
            parts.append("clickable")
        if not node.enabled:
            parts.append("disabled")
        lines.append("  " * depth + " ".join(parts))
    return "\n".join(lines)


def _quoted(value: str) -> str:
    flat = value.replace("\n", "\\n")
    if len(flat) > MAX_TEXT:
        flat = flat[:MAX_TEXT - 1] + "…"
    return json.dumps(flat, ensure_ascii=False)


@dataclass
class Scenario:
    scenario_id: str
    app: str
    package: str
    text: str
    expected: List[str]

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Scenario":
        return cls(data["scenario_id"], data["app"], data["package"], data["scenario"],
                   list(data["expected_results"]))

    def prompt_block(self) -> str:
        expected = "\n".join("  - " + e for e in self.expected)
        return "Scenario:\n  {}\nExpected results:\n{}".format(self.text, expected)


@dataclass
class Attempt:
    call: Dict[str, Any]
    step: Optional[Dict[str, Any]]
    verdict: str  # valid | invalid | parse_error | done | not_actionable_b
    diagnostic: Optional[Dict[str, Any]] = None


@dataclass
class PlannedStep:
    step_no: int
    snapshot_ms: float
    screen_nodes: int
    attempts: List[Attempt] = field(default_factory=list)
    accepted: Optional[Dict[str, Any]] = None


@dataclass
class GenerationResult:
    method: str
    provider: str
    scenario_id: str
    status: str  # completed | unresolved | budget_exceeded | llm_error
    ir: Optional[Dict[str, Any]]
    steps: List[PlannedStep]
    seconds: float
    llm_calls: int
    repairs: int

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _prompt(scenario: Scenario, done_steps: List[Step], screen: str,
            feedback: List[str]) -> str:
    done = "\n".join("  {}. {}".format(i + 1, json.dumps(s.to_dict(), ensure_ascii=False))
                     for i, s in enumerate(done_steps)) or "  (none yet)"
    parts = [
        "You write an Android UI test one step at a time in a JSON intermediate representation.",
        "Do not run any commands or tools. Answer with ONE JSON object and nothing else.",
        "", IR_GUIDE, scenario.prompt_block(), "", "Steps already done:", done, "",
        "Current screen (indented by containment; [n] is an element number, not a locator):",
        screen, "",
    ]
    if feedback:
        parts += ["Your previous answer for this step was rejected:"] + feedback + [""]
    parts += ['Answer {"step": {...}} with the next step, or {"done": true} if every expected '
              'result has been asserted.']
    return "\n".join(parts)


def generate(device: Device, scenario: Scenario, provider: str, method: str,
             max_steps: int = 15, max_repairs: int = 3, max_calls: int = 45,
             time_limit_s: float = 1200, settle_s: float = 1.0) -> GenerationResult:
    if method not in ("B", "C"):
        raise ValueError(method)
    start = time.perf_counter()
    device.reset_app(scenario.package)
    device.launch(scenario.package)
    done_steps: List[Step] = []
    log: List[PlannedStep] = []
    calls = repairs = 0
    status = "completed"

    def out_of_budget() -> bool:
        return calls >= max_calls or time.perf_counter() - start > time_limit_s

    for step_no in range(1, max_steps + 1):
        snap: Snapshot = device.snapshot()
        validator = IndexedValidator(snap.nodes)
        entry = PlannedStep(step_no, snap.captured_ms, len(snap.nodes))
        log.append(entry)
        screen = describe_screen(snap.nodes)
        feedback: List[str] = []
        accepted: Optional[Step] = None
        finished = False
        for attempt_no in range(max_repairs + 1):
            if out_of_budget():
                status = "budget_exceeded"
                break
            call = llm.complete(provider, _prompt(scenario, done_steps, screen, feedback))
            calls += 1
            if attempt_no > 0:
                repairs += 1
            if not call.ok:
                entry.attempts.append(Attempt(call.to_dict(), None, "llm_error"))
                status = "llm_error"
                break
            reply = llm.extract_json(call.text)
            if reply is not None and reply.get("done") is True:
                entry.attempts.append(Attempt(call.to_dict(), None, "done"))
                finished = True
                break
            try:
                step = Step.from_dict((reply or {}).get("step"))
            except (IRError, LocatorError, TypeError) as exc:
                entry.attempts.append(Attempt(call.to_dict(), None, "parse_error", {"error": str(exc)}))
                if method == "B":
                    status = "unresolved"
                    break
                feedback = ["  The answer was not a valid IR step: {}".format(exc)]
                continue
            if step.target is None:  # back
                entry.attempts.append(Attempt(call.to_dict(), step.to_dict(), "valid"))
                accepted = step
                break
            result = resolve(snap.nodes, validator, step.target)
            if method == "B":
                # No validation and no repair; an action needs exactly one element to act on.
                verdict = "valid" if (step.type not in ("tap", "replace_text") or result.is_valid) else "not_actionable_b"
                entry.attempts.append(Attempt(call.to_dict(), step.to_dict(), verdict,
                                              {"status": result.status, "matches": len(result.matches)}))
                if verdict == "valid":
                    accepted = step
                else:
                    status = "unresolved"
                break
            if result.is_valid:
                entry.attempts.append(Attempt(call.to_dict(), step.to_dict(), "valid",
                                              {"status": result.status}))
                accepted = step
                break
            diag = diagnose(snap.nodes, validator, step.target, result)
            entry.attempts.append(Attempt(call.to_dict(), step.to_dict(), "invalid", diag))
            feedback = ["  " + json.dumps(step.to_dict(), ensure_ascii=False),
                        "  Validator: " + json.dumps(diag, ensure_ascii=False)]
        if finished:
            break
        if accepted is None:
            if status == "completed":
                status = "unresolved"
            break
        entry.accepted = accepted.to_dict()
        done_steps.append(accepted)
        if accepted.type in ("tap", "replace_text"):
            node = snap.nodes[resolve(snap.nodes, validator, accepted.target).matches[0]]
            if accepted.type == "tap":
                device.tap_node(node)
            else:
                device.replace_text(node, accepted.value)
        elif accepted.type == "back":
            device.back()
        time.sleep(settle_s)
    else:
        status = "budget_exceeded"

    ir = TestIR(scenario.scenario_id, scenario.package, done_steps, version=1)
    has_assert = any(s.type.startswith("assert") for s in done_steps)
    if status == "completed" and not has_assert:
        status = "unresolved"
    return GenerationResult(method, provider, scenario.scenario_id, status,
                            ir.to_dict() if status == "completed" else ir.to_dict(),
                            log, time.perf_counter() - start, calls, repairs)

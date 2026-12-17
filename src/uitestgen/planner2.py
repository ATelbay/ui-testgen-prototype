"""Step-wise planner for Test IR v2 (iteration 2 of NIRM 3; methods C2 and B2).

Compared with ``planner.py`` (the NIRM 3 pilot, kept unchanged for reproducibility):

* **checkpoints** -- every expected result of the scenario gets an id (E1, E2, ...); an
  assertion names the checkpoint it covers, and ``done`` is refused while a checkpoint has
  no assertion (``require_coverage``);
* **locked expected values** -- within the repairs of one step the model may change the
  locator, not the expected value of ``assert_text``;
* **structural locators** -- text/description substrings, several labelled descendants and
  the immediate parent (``locator.py``); the screen description shows full class names and
  the grouping containers that the parent constraint refers to;
* **discriminating assertions** -- a ``result`` assertion must not already hold on the
  snapshot taken before the preceding action (``oracle.py``; ``check_discrimination``);
* **package scope** -- locators are resolved among nodes of the app under test, and the
  emitter adds ``By.pkg`` to the outer selector.

``method="C2"`` validates locators and discrimination with diagnostics and repairs;
``method="B2"`` is the ablation without screen-based checks (same prompts, same coverage rule,
same parse-error feedback). Actions are performed on the device as in ``planner.py``.
"""
from dataclasses import asdict, dataclass, field
import json
import time
from typing import Any, Dict, List, Optional

from . import llm, oracle
from .device import Device, Snapshot
from .ir import Checkpoint, IRError, Step, TestIR, checkpoints_from_expected
from .locator import LocatorError, describe_node, diagnose, resolve
from .validator import IndexedValidator

MAX_TEXT = 80

IR_GUIDE_V2 = """Test IR v2 step format (JSON):
  {"say": "<scenario sentence>", "type": "<type>", "target": <locator>, "value": "<string>",
   "checkpoint": "<E1, E2, ... for assertions>", "kind": "result | invariant"}
Step types:
  tap             -- tap the target element
  replace_text    -- replace the content of an editable target with "value"
  assert_visible  -- the target element is shown
  assert_text     -- the target element's text equals "value"
  assert_absent   -- the target element is not shown (e.g. it disappeared)
  back            -- press the system Back button (no target)
Locator: all given constraints must hold for ONE element on the screen.
  Own attributes, exact and case-sensitive: "text", "content_desc", "resource_id", "class_name"
  Substrings: "text_contains", "content_desc_contains"
  "clickable": true
  "has_descendant": {<locator>} or "has_descendants": [{<locator>}, ...] -- the element contains
      matching elements anywhere inside it (a row or button whose label is a child element)
  "has_parent": {<locator>} -- the element's immediate parent matches (e.g. a group that also
      contains another label); nested at most two levels
Assertions:
  - Every expected result (checkpoint) must be covered by at least one assertion step that names it in
    "checkpoint". Assert it on the screen where it holds. Never weaken an expected result, never change
    an expected value to match the screen.
  - kind "result" (default): the assertion shows the effect of the preceding action and must NOT already
    hold on the screen before that action; the validator checks this. kind "invariant": a state expected
    to hold both before and after (use it only for that).
Rules:
  - Use only attribute values that appear on the current screen, copied exactly; values shortened with
    "…" must not be used as exact values (use *_contains instead).
"""


def describe_screen_v3(nodes, package: Optional[str] = None) -> str:
    """Indented description: labelled/clickable/editable elements plus grouping containers."""
    children: Dict[int, List[int]] = {}
    for node in nodes:
        if node.parent is not None:
            children.setdefault(node.parent, []).append(node.index)

    def labelled(node) -> bool:
        return bool(node.text or node.content_desc or node.resource_id or node.clickable
                    or node.class_name.endswith("EditText"))

    has_label_below = [False] * len(nodes)
    for node in reversed(nodes):
        has_label_below[node.index] = labelled(node) or any(has_label_below[c] for c in children.get(node.index, []))
    keep, groups = set(), set()
    for node in nodes:
        if package is not None and node.package and node.package != package:
            continue
        if labelled(node):
            keep.add(node.index)
        elif sum(1 for c in children.get(node.index, []) if has_label_below[c]) >= 2 and node.parent is not None:
            keep.add(node.index)
            groups.add(node.index)
    lines = []
    for node in nodes:
        if node.index not in keep:
            continue
        depth, parent = 0, node.parent
        while parent is not None:
            if parent in keep:
                depth += 1
            parent = nodes[parent].parent
        parts = ["[{}] class_name={}".format(node.index, json.dumps(node.class_name))]
        if node.resource_id:
            parts.append("resource_id={}".format(json.dumps(node.resource_id)))
        if node.text:
            parts.append("text={}".format(_quoted(node.text)))
        if node.content_desc:
            parts.append("content_desc={}".format(_quoted(node.content_desc)))
        if node.clickable:
            parts.append("clickable")
        if not node.enabled:
            parts.append("disabled")
        if node.index in groups:
            parts.append("group")
        lines.append("  " * depth + " ".join(parts))
    return "\n".join(lines)


def _quoted(value: str) -> str:
    flat = value.replace("\n", "\\n")
    if len(flat) > MAX_TEXT:
        flat = flat[:MAX_TEXT - 1] + "…"
    return json.dumps(flat, ensure_ascii=False)


@dataclass
class Scenario2:
    scenario_id: str
    app: str
    package: str
    text: str
    checkpoints: List[Checkpoint]

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Scenario2":
        return cls(data["scenario_id"], data["app"], data["package"], data["scenario"],
                   checkpoints_from_expected(list(data["expected_results"])))

    def prompt_block(self) -> str:
        lines = "\n".join("  {}: {}".format(c.id, c.expected) for c in self.checkpoints)
        return "Scenario:\n  {}\nExpected results (checkpoints):\n{}".format(self.text, lines)


@dataclass
class Attempt2:
    call: Dict[str, Any]
    step: Optional[Dict[str, Any]]
    verdict: str  # valid | invalid | non_discriminating | parse_error | done | done_rejected | ...
    diagnostic: Optional[Dict[str, Any]] = None


@dataclass
class PlannedStep2:
    step_no: int
    snapshot_ms: float
    screen_nodes: int
    attempts: List[Attempt2] = field(default_factory=list)
    accepted: Optional[Dict[str, Any]] = None


@dataclass
class GenerationResult2:
    method: str
    provider: str
    scenario_id: str
    status: str  # completed | unresolved | budget_exceeded | llm_error
    ir: Dict[str, Any]
    steps: List[PlannedStep2]
    seconds: float
    llm_calls: int
    repairs: int
    rejected: Dict[str, int]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _prompt(scenario: Scenario2, done_steps: List[Step], screen: str, feedback: List[str]) -> str:
    done = "\n".join("  {}. {}".format(i + 1, json.dumps(s.to_dict(), ensure_ascii=False))
                     for i, s in enumerate(done_steps)) or "  (none yet)"
    parts = [
        "You write an Android UI test one step at a time in a JSON intermediate representation.",
        "Do not run any commands or tools. Answer with ONE JSON object and nothing else.",
        "", IR_GUIDE_V2, scenario.prompt_block(), "", "Steps already done:", done, "",
        "Current screen (indented by containment; [n] is an element number, not a locator; "
        "'group' marks a container of several labelled elements):", screen, "",
    ]
    if feedback:
        parts += ["Your previous answer for this step was rejected:"] + feedback + [""]
    parts += ['Answer {"step": {...}} with the next step, or {"done": true} when every checkpoint '
              'has been asserted.']
    return "\n".join(parts)


def _session_prompt(step_no: int, done_steps: List[Step], screen: str, feedback: List[str]) -> str:
    """Follow-up message of a single-session generation (C2s): the IR guide and the scenario were
    sent in the first message of the conversation and are not repeated."""
    if feedback:
        parts = ["Your previous answer for this step was rejected:"] + feedback + [
            "", "The screen has not changed (see the last screen above)."]
    else:
        done = "\n".join("  {}. {}".format(i + 1, json.dumps(s.to_dict(), ensure_ascii=False))
                         for i, s in enumerate(done_steps)) or "  (none yet)"
        parts = ["The previous step was accepted and performed. Steps done so far:", done, "",
                 "Current screen (same notation as before):", screen]
    parts += ["", 'Answer {"step": {...}} with the next step, or {"done": true} when every checkpoint '
              'has been asserted. ONE JSON object and nothing else.']
    return "\n".join(parts)


def generate2(device: Device, scenario: Scenario2, provider: str, method: str = "C2",
              require_coverage: bool = True, max_steps: int = 20, max_repairs: int = 3,
              max_calls: int = 60, time_limit_s: float = 1500, settle_s: float = 1.0,
              complete=None) -> GenerationResult2:
    if method not in ("B2", "C2", "C2s"):
        raise ValueError(method)
    screen_checks = method in ("C2", "C2s")
    session = llm.Session(provider) if method == "C2s" and complete is None else None
    complete = complete or llm.complete
    start = time.perf_counter()
    package = scenario.package
    device.reset_app(package)
    device.launch(package)
    ids = {c.id for c in scenario.checkpoints}
    done_steps: List[Step] = []
    log: List[PlannedStep2] = []
    calls = repairs = 0
    rejected = {"invalid": 0, "non_discriminating": 0, "done_rejected": 0, "parse_error": 0, "value_changed": 0}
    status = "completed"
    before_action: Optional[Snapshot] = None

    def out_of_budget() -> bool:
        return calls >= max_calls or time.perf_counter() - start > time_limit_s

    def reject(entry, call, step, verdict, diag, text):
        rejected[verdict] = rejected.get(verdict, 0) + 1
        entry.attempts.append(Attempt2(call.to_dict(), step.to_dict() if step else None, verdict, diag))
        return ["  " + (json.dumps(step.to_dict(), ensure_ascii=False) if step else "(no valid step)"),
                "  Validator: " + text]

    for step_no in range(1, max_steps + 1):
        snap: Snapshot = device.snapshot()
        validator = IndexedValidator(snap.nodes)
        entry = PlannedStep2(step_no, snap.captured_ms, len(snap.nodes))
        log.append(entry)
        screen = describe_screen_v3(snap.nodes, package)
        feedback: List[str] = []
        accepted: Optional[Step] = None
        finished = False
        locked_value: Optional[str] = None
        for attempt_no in range(max_repairs + 1):
            if out_of_budget():
                status = "budget_exceeded"
                break
            if session is not None and session.turns > 0:
                call = session.send(_session_prompt(step_no, done_steps, screen, feedback))
            elif session is not None:
                call = session.send(_prompt(scenario, done_steps, screen, feedback))
            else:
                call = complete(provider, _prompt(scenario, done_steps, screen, feedback))
            calls += 1
            if attempt_no > 0:
                repairs += 1
            if not call.ok:
                entry.attempts.append(Attempt2(call.to_dict(), None, "llm_error"))
                status = "llm_error"
                break
            reply = llm.extract_json(call.text) or {}
            if reply.get("done") is True:
                missing = TestIR(scenario.scenario_id, package, done_steps, scenario.checkpoints).uncovered()
                if require_coverage and missing:
                    feedback = reject(entry, call, None, "done_rejected", {"uncovered": missing},
                                      "not done: checkpoints {} have no assertion yet; assert each on the "
                                      "screen where it holds (navigate there if needed).".format(missing))
                    continue
                entry.attempts.append(Attempt2(call.to_dict(), None, "done"))
                finished = True
                break
            try:
                step = Step.from_dict(reply.get("step"))
            except (IRError, LocatorError, TypeError) as exc:
                feedback = reject(entry, call, None, "parse_error", {"error": str(exc)},
                                  "the answer was not a valid IR v2 step: {}".format(exc))
                continue
            if step.checkpoint is not None and step.checkpoint not in ids:
                feedback = reject(entry, call, step, "parse_error", {"unknown_checkpoint": step.checkpoint},
                                  "unknown checkpoint {}; use one of {}".format(step.checkpoint, sorted(ids)))
                continue
            if step.type == "assert_text":
                if locked_value is not None and step.value != locked_value:
                    feedback = reject(entry, call, step, "value_changed", {"expected_value": locked_value},
                                      "do not change the expected value {!r}; change the locator "
                                      "instead.".format(locked_value))
                    continue
                locked_value = step.value
            if step.target is None:
                entry.attempts.append(Attempt2(call.to_dict(), step.to_dict(), "valid"))
                accepted = step
                break
            result = resolve(snap.nodes, validator, step.target, package)
            if screen_checks and step.type == "assert_absent":
                if result.matches:
                    diag = {"status": "present", "locator": step.target.to_dict(),
                            "matches": [describe_node(snap.nodes, i, True) for i in result.matches[:4]],
                            "hint": "assert_absent needs a locator that matches nothing on the current screen."}
                    feedback = reject(entry, call, step, "invalid", diag, json.dumps(diag, ensure_ascii=False))
                    continue
            elif screen_checks and not result.is_valid:
                diag = diagnose(snap.nodes, validator, step.target, result, full_class=True)
                feedback = reject(entry, call, step, "invalid", diag, json.dumps(diag, ensure_ascii=False))
                continue
            elif screen_checks and step.type == "assert_text" and snap.nodes[result.matches[0]].text != step.value:
                diag = {"status": "value_mismatch", "expected": step.value,
                        "actual": snap.nodes[result.matches[0]].text,
                        "hint": "The element's text differs from the expected value; target the element "
                                "that shows the expected result, or assert it on the screen where it holds."}
                feedback = reject(entry, call, step, "invalid", diag, json.dumps(diag, ensure_ascii=False))
                continue
            if not screen_checks and step.type in ("tap", "replace_text") and not result.is_valid:
                entry.attempts.append(Attempt2(call.to_dict(), step.to_dict(), "not_actionable_b",
                                               {"status": result.status, "matches": len(result.matches)}))
                status = "unresolved"
                break
            if screen_checks and step.is_assertion and before_action is not None:
                diag = oracle.non_discriminating(before_action.nodes, step, package)
                if diag is not None:
                    feedback = reject(entry, call, step, "non_discriminating", diag,
                                      json.dumps(diag, ensure_ascii=False))
                    continue
            entry.attempts.append(Attempt2(call.to_dict(), step.to_dict(), "valid", {"status": result.status}))
            accepted = step
            break
        if finished:
            break
        if accepted is None:
            if status == "completed":
                status = "unresolved"
            break
        entry.accepted = accepted.to_dict()
        done_steps.append(accepted)
        if accepted.type in ("tap", "replace_text", "back"):
            before_action = snap
            if accepted.type == "back":
                device.back()
            else:
                node = snap.nodes[resolve(snap.nodes, validator, accepted.target, package).matches[0]]
                if accepted.type == "tap":
                    device.tap_node(node)
                else:
                    device.replace_text(node, accepted.value)
        time.sleep(settle_s)
    else:
        status = "budget_exceeded"

    if session is not None:
        session.close()
    ir = TestIR(scenario.scenario_id, package, done_steps, scenario.checkpoints)
    if status == "completed" and (ir.uncovered() if require_coverage else not any(s.is_assertion for s in done_steps)):
        status = "unresolved"
    return GenerationResult2(method, provider, scenario.scenario_id, status, ir.to_dict(), log,
                             time.perf_counter() - start, calls, repairs, rejected)

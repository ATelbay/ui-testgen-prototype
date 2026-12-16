"""Repair of a Test IR after a behaviour-preserving UI change (iteration 3, experiment R).

A test is replayed step by step: first on the original build (``capture``: one snapshot before every
step), then on the changed build (``repair``). On the changed build every step is checked against the
current screen; a step needs repair if its locator no longer satisfies the step type or if an
assertion became vacuous (it already holds on the screen before the preceding action, e.g. an
``assert_absent`` whose element was renamed). Repair is tried in two stages:

* R-det (no model): the elements of the old and the new screen of the same step are paired by a
  heuristic (same package, class and clickable flag, greedy by distance of the centres up to 120 px,
  with a bonus for equal labels); labels that differ between paired elements form a rename map, which
  is applied to the step's locator. The map may contain spurious entries (unrelated neighbours paired);
  only entries that occur in the locator are used, and the result is accepted only if it satisfies the
  step type, is not vacuous and points to the element paired with the one the old locator found.
* R-LLM (fallback): the model that generated the test proposes a new locator for the same step from
  the step sentence, the old locator, the diagnostic and the screen description, up to three
  attempts, validated in the same way. Step type, value, checkpoint and kind are locked.
"""
from dataclasses import asdict, dataclass, field, replace
import json
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import llm, oracle
from .device import Device, Snapshot
from .ir import Step, TestIR
from .locator import Locator, LocatorError, diagnose, resolve
from .planner2 import describe_screen_v3
from .snapshot import UiNode
from .validator import IndexedValidator

ACTIONS = ("tap", "replace_text")


@dataclass
class StepLog:
    index: int
    type: str
    trigger: Optional[str] = None  # None = unchanged step
    method: Optional[str] = None  # det | llm | failed
    old_target: Optional[Dict[str, Any]] = None
    new_target: Optional[Dict[str, Any]] = None
    rename_map: Dict[str, str] = field(default_factory=dict)
    paired: Optional[bool] = None
    llm_calls: int = 0
    usage: List[Dict[str, Any]] = field(default_factory=list)
    attempts: List[Dict[str, Any]] = field(default_factory=list)


@dataclass
class RepairResult:
    status: str  # unchanged | repaired | unrepaired | replay_error
    ir: Dict[str, Any]
    steps: List[StepLog]
    seconds: float
    llm_calls: int
    error: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# --- step checks ------------------------------------------------------------------------

def check_step(step: Step, nodes: Sequence[UiNode], before: Optional[Sequence[UiNode]],
               package: str) -> Tuple[bool, str, List[int]]:
    """(ok, reason, matches) of a step with a target on the current screen."""
    validator = IndexedValidator(nodes)
    result = resolve(nodes, validator, step.target, package)
    matches = list(result.matches)
    if step.type == "assert_absent":
        if matches:
            return False, "present", matches
    elif not result.is_valid:
        return False, result.status, matches
    elif step.type == "assert_text" and nodes[matches[0]].text != step.value:
        return False, "value_mismatch", matches
    if step.is_assertion and before is not None and oracle.non_discriminating(before, step, package):
        return False, "vacuous" if step.type == "assert_absent" else "non_discriminating", matches
    return True, "ok", matches


def _center(node: UiNode) -> Tuple[float, float]:
    left, top, right, bottom = node.bounds
    return (left + right) / 2.0, (top + bottom) / 2.0


def pair_nodes(old: Sequence[UiNode], new: Sequence[UiNode], package: str,
               max_distance: float = 120.0) -> Dict[int, int]:
    """One-to-one pairing old index -> new index by package, class, clickable flag and position."""
    candidates = []
    for o in old:
        if o.package != package:
            continue
        ox, oy = _center(o)
        for n in new:
            if n.package != package or n.class_name != o.class_name or n.clickable != o.clickable:
                continue
            nx, ny = _center(n)
            dist = ((ox - nx) ** 2 + (oy - ny) ** 2) ** 0.5
            if dist <= max_distance:
                same_label = (o.text == n.text) + (o.content_desc == n.content_desc)
                candidates.append((dist - 50 * same_label, o.index, n.index))
    candidates.sort()
    pairs, used_old, used_new = {}, set(), set()
    for _, oi, ni in candidates:
        if oi in used_old or ni in used_new:
            continue
        pairs[oi] = ni
        used_old.add(oi)
        used_new.add(ni)
    return pairs


def rename_map(old: Sequence[UiNode], new: Sequence[UiNode], pairs: Dict[int, int]) -> Dict[str, str]:
    """Labels that differ between paired elements (ambiguous renames are dropped)."""
    mapping: Dict[str, Optional[str]] = {}
    for oi, ni in pairs.items():
        for attr in ("text", "content_desc"):
            a, b = getattr(old[oi], attr), getattr(new[ni], attr)
            if a and b and a != b:
                if a in mapping and mapping[a] != b:
                    mapping[a] = None
                else:
                    mapping[a] = b
    return {k: v for k, v in mapping.items() if v is not None}


def apply_map(locator: Locator, mapping: Dict[str, str]) -> Locator:
    def fix(data: Any) -> Any:
        if isinstance(data, list):
            return [fix(x) for x in data]
        if not isinstance(data, dict):
            return data
        out = {}
        for key, value in data.items():
            if key in ("text", "content_desc") and isinstance(value, str):
                out[key] = mapping.get(value, value)
            elif key in ("text_contains", "content_desc_contains") and isinstance(value, str):
                new = mapping.get(value)
                if new is None:
                    for old_label, new_label in mapping.items():
                        if value in old_label and value not in new_label:
                            new = new_label
                            break
                out[key] = new or value
            else:
                out[key] = fix(value)
        return out
    return Locator.from_dict(fix(locator.to_dict()))


# --- replay ---------------------------------------------------------------------------------

def _perform(device: Device, step: Step, nodes: Sequence[UiNode], package: str) -> None:
    if step.type == "back":
        device.back()
        return
    if step.type in ACTIONS:
        node = nodes[resolve(nodes, IndexedValidator(nodes), step.target, package).matches[0]]
        if step.type == "tap":
            device.tap_node(node)
        else:
            device.replace_text(node, step.value)


def capture(device: Device, ir: TestIR, settle_s: float = 1.0) -> List[Snapshot]:
    """Replay the IR on the installed build; snapshot before every step (raises on a broken step)."""
    package = ir.app
    device.reset_app(package)
    device.launch(package)
    snaps: List[Snapshot] = []
    before: Optional[Snapshot] = None
    for step in ir.steps:
        snap = device.snapshot()
        snaps.append(snap)
        if step.target is not None:
            ok, reason, _ = check_step(step, snap.nodes, before.nodes if (before and step.is_assertion) else None, package)
            if not ok and reason not in ("non_discriminating",):
                raise RuntimeError("step {} ({}) fails on the original build: {}".format(len(snaps), step.type, reason))
        if step.type in ACTIONS + ("back",):
            before = snap
            _perform(device, step, snap.nodes, package)
        time.sleep(settle_s)
    return snaps


LOCATOR_HELP = """Locator: all given constraints must hold for ONE element on the screen.
  Own attributes, exact and case-sensitive: "text", "content_desc", "resource_id", "class_name"
  Substrings: "text_contains", "content_desc_contains"; "clickable": true or false
  "has_descendant": {<locator>} or "has_descendants": [{<locator>}, ...]; "has_parent": {<locator>}
  (relations nested at most two levels). Use only attribute values that appear on the screen."""


def _repair_prompt(step: Step, diag: Dict[str, Any], screen: str, before_screen: Optional[str],
                   feedback: List[str]) -> str:
    parts = [
        "You maintain an Android UI test written in a JSON intermediate representation. The app's user",
        "interface has changed (labels may have been renamed) and the locator of one step no longer works.",
        "Do not run any commands or tools. Answer with ONE JSON object and nothing else.", "",
        "Step: " + json.dumps({k: v for k, v in step.to_dict().items() if k != "target"}, ensure_ascii=False),
        "Old locator: " + json.dumps(step.target.to_dict(), ensure_ascii=False),
        "Problem on the current screen: " + json.dumps(diag, ensure_ascii=False), "", LOCATOR_HELP, "",
    ]
    if step.type == "assert_absent" and before_screen is not None:
        parts += ["The element must disappear after the previous action. Screen BEFORE that action "
                  "(the locator must match the element there):", before_screen, "",
                  "Screen AFTER the action (the locator must match nothing there):", screen, ""]
    else:
        parts += ["Current screen (indented by containment; [n] is an element number, not a locator):", screen, ""]
    if feedback:
        parts += ["Your previous answer was rejected:"] + feedback + [""]
    parts += ['Answer {"target": {...}} with a new locator for the SAME element and the same meaning of the step. '
              "Do not change the step type, its value or what it checks."]
    return "\n".join(parts)


def repair(device: Device, ir: TestIR, old_snaps: Sequence[Snapshot], provider: Optional[str],
           use_llm: bool = True, max_attempts: int = 3, settle_s: float = 1.0) -> RepairResult:
    start = time.perf_counter()
    package = ir.app
    device.reset_app(package)
    device.launch(package)
    new_steps: List[Step] = []
    log: List[StepLog] = []
    calls = 0
    status = "unchanged"
    before_new: Optional[Snapshot] = None
    before_old: Optional[Snapshot] = None
    for i, step in enumerate(ir.steps):
        snap = device.snapshot()
        nodes, old_nodes = snap.nodes, old_snaps[i].nodes
        entry = StepLog(i + 1, step.type)
        current = step
        if step.target is not None:
            before = before_new.nodes if (before_new is not None and step.is_assertion) else None
            ok, reason, _ = check_step(step, nodes, before, package)
            if not ok:
                entry.trigger, entry.old_target = reason, step.target.to_dict()
                # --- R-det: rename map from paired elements of the old and new screens -------------
                pairs = pair_nodes(old_nodes, nodes, package)
                mapping = rename_map(old_nodes, nodes, pairs)
                if before_old is not None and before_new is not None:
                    pairs_before = pair_nodes(before_old.nodes, before_new.nodes, package)
                    mapping.update(rename_map(before_old.nodes, before_new.nodes, pairs_before))
                else:
                    pairs_before = {}
                entry.rename_map = mapping
                accepted = None
                if mapping:
                    try:
                        cand = replace(step, target=apply_map(step.target, mapping))
                    except LocatorError:
                        cand = None
                    if cand is not None and cand.target != step.target:
                        ok2, _, matches = check_step(cand, nodes, before, package)
                        if ok2:
                            # same element: the old locator's element on the old screen is paired
                            # with the new locator's element on the new screen
                            if step.type == "assert_absent":
                                old_m = [m for m in _matches(step.target, before_old.nodes, package)] if before_old else []
                                new_m = _matches(cand.target, before_new.nodes, package) if before_new else []
                                mapped = [pairs_before.get(m) for m in old_m]
                                paired = bool(old_m) and None not in mapped and sorted(mapped) == sorted(new_m)
                            else:
                                old_m = _matches(step.target, old_nodes, package)
                                paired = len(old_m) == 1 and pairs.get(old_m[0]) == matches[0]
                            entry.paired = paired
                            if paired:
                                accepted = cand
                                entry.method = "det"
                # --- R-LLM fallback -------------------------------------------------------------------
                if accepted is None and use_llm and provider:
                    screen = describe_screen_v3(nodes, package)
                    before_screen = describe_screen_v3(before_new.nodes, package) if before_new is not None else None
                    validator = IndexedValidator(nodes)
                    diag = diagnose(nodes, validator, step.target, resolve(nodes, validator, step.target, package),
                                    full_class=True) if reason != "vacuous" else {
                        "status": "vacuous", "hint": "the locator matches nothing even before the action, "
                                                     "so the assertion would pass whatever the app does"}
                    feedback: List[str] = []
                    for _ in range(max_attempts):
                        call = llm.complete(provider, _repair_prompt(step, diag, screen, before_screen, feedback))
                        calls += 1
                        entry.llm_calls += 1
                        entry.usage.append(call.usage)
                        reply = llm.extract_json(call.text) or {}
                        try:
                            cand = replace(step, target=Locator.from_dict(reply.get("target")))
                        except (LocatorError, TypeError, ValueError) as exc:
                            feedback = ["  invalid locator: {}".format(exc)]
                            entry.attempts.append({"reply": call.text[:500], "verdict": "parse_error"})
                            continue
                        ok3, reason3, _ = check_step(cand, nodes, before, package)
                        entry.attempts.append({"target": cand.target.to_dict(), "verdict": reason3})
                        if ok3:
                            accepted = cand
                            entry.method = "llm"
                            break
                        feedback = ["  " + json.dumps(cand.target.to_dict(), ensure_ascii=False),
                                    "  Validator: " + reason3]
                if accepted is None:
                    entry.method = "failed"
                    log.append(entry)
                    return RepairResult("unrepaired", ir.to_dict(), log, time.perf_counter() - start, calls)
                current = accepted
                entry.new_target = current.target.to_dict()
                status = "repaired"
        new_steps.append(current)
        log.append(entry)
        if current.type in ACTIONS + ("back",):
            before_new, before_old = snap, old_snaps[i]
            _perform(device, current, nodes, package)
        time.sleep(settle_s)
    repaired = TestIR(ir.scenario_id, ir.app, new_steps, ir.checkpoints, ir.version)
    return RepairResult(status, repaired.to_dict(), log, time.perf_counter() - start, calls)


def _matches(locator: Locator, nodes: Sequence[UiNode], package: str) -> List[int]:
    from .locator import match_set
    return match_set(nodes, IndexedValidator(nodes), locator, package)


def invariants_kept(old: TestIR, new: TestIR) -> bool:
    """Only locators may change: order, types, values, checkpoints and kinds are the same."""
    if len(old.steps) != len(new.steps):
        return False
    for a, b in zip(old.steps, new.steps):
        if (a.type, a.value, a.checkpoint, a.effective_kind, a.say) != (b.type, b.value, b.checkpoint, b.effective_kind, b.say):
            return False
    return True

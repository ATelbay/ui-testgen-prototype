"""Discriminating power of assertions (IR v2).

An assertion of kind ``result`` is meant to show the effect of the preceding action. It is
*non-discriminating* if it already holds on the snapshot taken before that action: then a
test with this assertion would also pass if the action had no effect. Typical cases from the
NIRM 3 pilot: after typing a message and pressing Send, ``By.text(message)`` already matched the
input field before Send; after opening an email, ``By.text(subject)`` already matched the
search result before the tap.

The check is deterministic and uses only snapshots, like the locator validator:

* ``assert_visible`` holds before if its locator matched any element before;
* ``assert_text`` holds before if a matched element had the expected text before;
* ``assert_absent`` holds before if its locator matched nothing before.

Assertions of kind ``invariant`` (states that hold before and after, e.g. "the chat is still
open") are exempt and reported separately.
"""
from typing import Any, Dict, Optional, Sequence

from .ir import Step
from .locator import describe_node, match_set
from .snapshot import UiNode
from .validator import IndexedValidator


def holds(nodes: Sequence[UiNode], step: Step, package: Optional[str] = None) -> bool:
    """Whether the assertion step would pass on this snapshot (ignoring uniqueness)."""
    matches = match_set(nodes, IndexedValidator(nodes), step.target, package)
    if step.type == "assert_visible":
        return bool(matches)
    if step.type == "assert_text":
        return any(nodes[i].text == step.value for i in matches)
    if step.type == "assert_absent":
        return not matches
    raise ValueError("not an assertion: {}".format(step.type))


def non_discriminating(before: Sequence[UiNode], step: Step,
                       package: Optional[str] = None, max_items: int = 4) -> Optional[Dict[str, Any]]:
    """Diagnostic if a result assertion already held before the preceding action, else None."""
    if not step.is_assertion or step.effective_kind != "result":
        return None
    if not holds(before, step, package):
        return None
    diagnostic: Dict[str, Any] = {
        "status": "non_discriminating",
        "assertion": step.to_dict(),
        "hint": ("This assertion already held on the screen BEFORE the last action, so it would "
                 "also pass if the action had no effect. Make it specific to the new state (for "
                 "example constrain class_name, or the parent group with has_parent, or assert "
                 "that something is gone with assert_absent), or mark it kind=invariant if it is "
                 "meant to hold both before and after the action."),
    }
    if step.type != "assert_absent":
        matches = match_set(before, IndexedValidator(before), step.target, package)
        diagnostic["matched_before"] = [describe_node(before, i, True) for i in matches[:max_items]]
    return diagnostic

"""Locators of the Test IR and their resolution against a UI snapshot.

A locator is a conjunction of exact-match constraints on the element's own
attributes (resource-id, text, content description, class), an optional
``clickable`` flag and an optional ``has_descendant`` constraint. The last
one expresses a *label anchor*: the element is found through a labelled
descendant, as in UIAutomator ``By.clickable(true).hasDescendant(By.text(s))``.

The Python semantics follow UIAutomator: ``has_descendant`` holds for every
element whose subtree (excluding the element itself) contains a match of the
inner locator, at any depth. The match set is therefore the set of all such
ancestors that also satisfy the outer constraints; it is ambiguous when a
clickable list row and a clickable button inside it both contain the label.
"""
from dataclasses import dataclass
import difflib
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .snapshot import UiNode
from .validator import ABSENT, AMBIGUOUS, FOUND, Selector, ValidationResult

OWN_FIELDS = ("resource_id", "text", "content_desc", "class_name")
_ALL_KEYS = OWN_FIELDS + ("clickable", "has_descendant")


class LocatorError(ValueError):
    """Raised for a malformed locator."""


@dataclass(frozen=True)
class Locator:
    resource_id: Optional[str] = None
    text: Optional[str] = None
    content_desc: Optional[str] = None
    class_name: Optional[str] = None
    clickable: Optional[bool] = None
    has_descendant: Optional["Locator"] = None

    def __post_init__(self) -> None:
        if not self.own_criteria() and self.clickable is None and self.has_descendant is None:
            raise LocatorError("locator must constrain at least one field")
        inner = self.has_descendant
        if inner is not None and inner.has_descendant is not None:
            raise LocatorError("nested has_descendant is not supported")

    def own_criteria(self) -> Dict[str, str]:
        return {f: getattr(self, f) for f in OWN_FIELDS if getattr(self, f) is not None}

    @classmethod
    def from_dict(cls, data: Any) -> "Locator":
        if not isinstance(data, dict):
            raise LocatorError("locator must be a JSON object, got {!r}".format(data))
        unknown = set(data) - set(_ALL_KEYS)
        if unknown:
            raise LocatorError("unknown locator keys: {}".format(sorted(unknown)))
        kwargs: Dict[str, Any] = {}
        for field in OWN_FIELDS:
            if field in data and data[field] is not None:
                if not isinstance(data[field], str) or data[field] == "":
                    raise LocatorError("{} must be a non-empty string".format(field))
                kwargs[field] = data[field]
        if data.get("clickable") is not None:
            if not isinstance(data["clickable"], bool):
                raise LocatorError("clickable must be true or false")
            kwargs["clickable"] = data["clickable"]
        if data.get("has_descendant") is not None:
            kwargs["has_descendant"] = cls.from_dict(data["has_descendant"])
        return cls(**kwargs)

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = dict(self.own_criteria())
        if self.clickable is not None:
            result["clickable"] = self.clickable
        if self.has_descendant is not None:
            result["has_descendant"] = self.has_descendant.to_dict()
        return result


def _matches_outer(node: UiNode, locator: Locator) -> bool:
    if locator.clickable is not None and node.clickable != locator.clickable:
        return False
    return all(getattr(node, f) == v for f, v in locator.own_criteria().items())


def match_set(nodes: Sequence[UiNode], validator, locator: Locator) -> List[int]:
    """Indices of all nodes matched by ``locator`` (document order)."""
    if locator.has_descendant is not None:
        inner = match_set(nodes, validator, locator.has_descendant)
        ancestors = set()
        for index in inner:
            parent = nodes[index].parent
            while parent is not None and parent not in ancestors:
                ancestors.add(parent)
                parent = nodes[parent].parent
        pool = sorted(ancestors)
    elif locator.own_criteria():
        pool = list(validator.validate(Selector(**locator.own_criteria())).matches)
    else:
        pool = [node.index for node in nodes]
    return [i for i in pool if _matches_outer(nodes[i], locator)]


def resolve(nodes: Sequence[UiNode], validator, locator: Locator) -> ValidationResult:
    """Classify the locator as found (one match), ambiguous or absent."""
    matches = match_set(nodes, validator, locator)
    if not matches:
        return ValidationResult(ABSENT, (), False)
    if len(matches) > 1:
        return ValidationResult(AMBIGUOUS, tuple(matches), False)
    node = nodes[matches[0]]
    return ValidationResult(FOUND, (node.index,), node.visible and node.enabled)


# --- diagnostics for repair feedback ------------------------------------------------

def labels_inside(nodes: Sequence[UiNode], index: int, limit: int = 4) -> List[str]:
    """Texts and content descriptions in the subtree of ``index`` (pre-order)."""
    depth = nodes[index].depth
    labels: List[str] = []
    for node in nodes[index:]:
        if node.index != index and node.depth <= depth:
            break
        for value in (node.text, node.content_desc):
            if value and value not in labels:
                labels.append(_short(value))
        if len(labels) >= limit:
            break
    return labels


def _short(value: str, width: int = 60) -> str:
    value = " ".join(value.split())
    return value if len(value) <= width else value[: width - 1] + "…"


def describe_node(nodes: Sequence[UiNode], index: int) -> Dict[str, Any]:
    node = nodes[index]
    info: Dict[str, Any] = {"index": index, "class": node.class_name.rsplit(".", 1)[-1]}
    for field in ("resource_id", "text", "content_desc"):
        if getattr(node, field):
            info[field] = _short(getattr(node, field))
    info["clickable"] = node.clickable
    labels = labels_inside(nodes, index)
    if labels:
        info["labels_inside"] = labels
    return info


def diagnose(nodes: Sequence[UiNode], validator, locator: Locator,
             result: ValidationResult, max_items: int = 6) -> Dict[str, Any]:
    """Deterministic diagnostic returned to the planner for an invalid locator."""
    diagnostic: Dict[str, Any] = {"status": result.status, "locator": locator.to_dict()}
    if result.status == AMBIGUOUS:
        diagnostic["match_count"] = len(result.matches)
        diagnostic["candidates"] = [describe_node(nodes, i) for i in result.matches[:max_items]]
        diagnostic["hint"] = ("Several elements match. Add a constraint that only one of them "
                              "satisfies, e.g. a label inside it that is unique on the screen.")
    elif result.status == ABSENT:
        wanted = [v for v in _flat_values(locator) if v]
        scored: List[Tuple[float, int]] = []
        for node in nodes:
            best = 0.0
            for value in (node.text, node.content_desc, node.resource_id):
                if not value:
                    continue
                for target in wanted:
                    best = max(best, difflib.SequenceMatcher(None, value.lower(), target.lower()).ratio())
            if best > 0.5:
                scored.append((best, node.index))
        scored.sort(key=lambda item: (-item[0], item[1]))
        diagnostic["closest"] = [describe_node(nodes, i) for _, i in scored[:max_items]]
        diagnostic["hint"] = ("No element matches. Use only attribute values that occur on the "
                              "current screen.")
    elif result.status == FOUND and not result.actionable:
        diagnostic["status"] = "not_actionable"
        diagnostic["element"] = describe_node(nodes, result.matches[0])
        diagnostic["hint"] = "The only match is disabled or has empty bounds."
    return diagnostic


def _flat_values(locator: Locator) -> List[str]:
    values = list(locator.own_criteria().values())
    if locator.has_descendant is not None:
        values.extend(_flat_values(locator.has_descendant))
    return values

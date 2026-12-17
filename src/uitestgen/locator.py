"""Locators of the Test IR and their resolution against a UI snapshot.

A locator is a conjunction of constraints on one element:

* exact matches of its own attributes (resource-id, text, content description, class);
* substring matches ``text_contains`` and ``content_desc_contains``;
* the ``clickable`` flag;
* ``has_descendant`` / ``has_descendants``: the element's subtree (excluding the element)
  contains a match of each inner locator, at any depth -- a *label anchor*, as in
  UIAutomator ``By.clickable(true).hasDescendant(By.text(s))``;
* ``has_parent``: the element's immediate parent matches the inner locator, as in
  UIAutomator ``hasParent`` (IR v2, structural locators).

The Python semantics follow UIAutomator, so the match set of a label anchor contains
every ancestor of the label that satisfies the outer constraints: a clickable list row and
a clickable button inside it that both contain the label make the locator ambiguous.
Relational constraints may be nested up to ``MAX_DEPTH`` levels. When ``package`` is given,
only nodes of that package are matched (the emitter adds ``By.pkg`` to the outer selector).
"""
from dataclasses import dataclass
import difflib
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from .snapshot import UiNode
from .validator import ABSENT, AMBIGUOUS, FOUND, Selector, ValidationResult

OWN_FIELDS = ("resource_id", "text", "content_desc", "class_name")
CONTAINS_FIELDS = (("text_contains", "text"), ("content_desc_contains", "content_desc"))
_ALL_KEYS = OWN_FIELDS + tuple(f for f, _ in CONTAINS_FIELDS) + (
    "clickable", "has_descendant", "has_descendants", "has_parent")
MAX_DEPTH = 2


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
    text_contains: Optional[str] = None
    content_desc_contains: Optional[str] = None
    has_descendants: Tuple["Locator", ...] = ()
    has_parent: Optional["Locator"] = None

    def __post_init__(self) -> None:
        if not (self.own_criteria() or self.contains_criteria() or self.clickable is not None
                or self.descendants() or self.has_parent is not None):
            raise LocatorError("locator must constrain at least one field")
        if self.depth() > MAX_DEPTH:
            raise LocatorError("relational constraints may be nested at most {} levels".format(MAX_DEPTH))

    def own_criteria(self) -> Dict[str, str]:
        return {f: getattr(self, f) for f in OWN_FIELDS if getattr(self, f) is not None}

    def contains_criteria(self) -> Dict[str, str]:
        """Node attribute -> required substring."""
        return {attr: getattr(self, f) for f, attr in CONTAINS_FIELDS if getattr(self, f) is not None}

    def descendants(self) -> Tuple["Locator", ...]:
        single = (self.has_descendant,) if self.has_descendant is not None else ()
        return single + tuple(self.has_descendants)

    def depth(self) -> int:
        inner = list(self.descendants()) + ([self.has_parent] if self.has_parent is not None else [])
        return 0 if not inner else 1 + max(i.depth() for i in inner)

    def is_v1(self) -> bool:
        """True if the locator uses only the IR v1 vocabulary."""
        return (not self.contains_criteria() and not self.has_descendants and self.has_parent is None
                and (self.has_descendant is None or self.has_descendant.is_v1()))

    @classmethod
    def from_dict(cls, data: Any) -> "Locator":
        if not isinstance(data, dict):
            raise LocatorError("locator must be a JSON object, got {!r}".format(data))
        unknown = set(data) - set(_ALL_KEYS)
        if unknown:
            raise LocatorError("unknown locator keys: {}".format(sorted(unknown)))
        kwargs: Dict[str, Any] = {}
        for field in OWN_FIELDS + tuple(f for f, _ in CONTAINS_FIELDS):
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
        if data.get("has_descendants") is not None:
            items = data["has_descendants"]
            if not isinstance(items, list) or not items:
                raise LocatorError("has_descendants must be a non-empty list of locators")
            kwargs["has_descendants"] = tuple(cls.from_dict(i) for i in items)
        if data.get("has_parent") is not None:
            kwargs["has_parent"] = cls.from_dict(data["has_parent"])
        return cls(**kwargs)

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = dict(self.own_criteria())
        for field, _ in CONTAINS_FIELDS:
            if getattr(self, field) is not None:
                result[field] = getattr(self, field)
        if self.clickable is not None:
            result["clickable"] = self.clickable
        if self.has_descendant is not None:
            result["has_descendant"] = self.has_descendant.to_dict()
        if self.has_descendants:
            result["has_descendants"] = [d.to_dict() for d in self.has_descendants]
        if self.has_parent is not None:
            result["has_parent"] = self.has_parent.to_dict()
        return result


def _matches_attributes(node: UiNode, locator: Locator) -> bool:
    if locator.clickable is not None and node.clickable != locator.clickable:
        return False
    if not all(getattr(node, f) == v for f, v in locator.own_criteria().items()):
        return False
    return all(v in getattr(node, attr) for attr, v in locator.contains_criteria().items())


def _ancestors(nodes: Sequence[UiNode], indices) -> Set[int]:
    result: Set[int] = set()
    for index in indices:
        parent = nodes[index].parent
        while parent is not None and parent not in result:
            result.add(parent)
            parent = nodes[parent].parent
    return result


def match_set(nodes: Sequence[UiNode], validator, locator: Locator,
              package: Optional[str] = None) -> List[int]:
    """Indices of all nodes matched by ``locator`` (document order)."""
    descendant_sets = [_ancestors(nodes, match_set(nodes, validator, d)) for d in locator.descendants()]
    parent_set = (set(match_set(nodes, validator, locator.has_parent))
                  if locator.has_parent is not None else None)
    if locator.own_criteria():
        pool = list(validator.validate(Selector(**locator.own_criteria())).matches)
    elif descendant_sets:
        pool = sorted(min(descendant_sets, key=len))
    elif parent_set is not None:
        pool = [n.index for n in nodes if n.parent in parent_set]
    else:
        pool = [n.index for n in nodes]
    result = []
    for i in pool:
        node = nodes[i]
        if package is not None and node.package != package:
            continue
        if not _matches_attributes(node, locator):
            continue
        if any(i not in s for s in descendant_sets):
            continue
        if parent_set is not None and node.parent not in parent_set:
            continue
        result.append(i)
    return result


def resolve(nodes: Sequence[UiNode], validator, locator: Locator,
            package: Optional[str] = None) -> ValidationResult:
    """Classify the locator as found (one match), ambiguous or absent."""
    matches = match_set(nodes, validator, locator, package)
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


def describe_node(nodes: Sequence[UiNode], index: int, full_class: bool = False) -> Dict[str, Any]:
    """Node summary for diagnostics; ``full_class`` writes the class as the locator field (IR v2)."""
    node = nodes[index]
    if full_class:
        info: Dict[str, Any] = {"index": index, "class_name": node.class_name}
    else:  # pilot (IR v1) format
        info = {"index": index, "class": node.class_name.rsplit(".", 1)[-1]}
    for field in ("resource_id", "text", "content_desc"):
        if getattr(node, field):
            info[field] = _short(getattr(node, field))
    info["clickable"] = node.clickable
    labels = labels_inside(nodes, index)
    if labels:
        info["labels_inside"] = labels
    return info


def diagnose(nodes: Sequence[UiNode], validator, locator: Locator,
             result: ValidationResult, max_items: int = 6, full_class: bool = False) -> Dict[str, Any]:
    """Deterministic diagnostic returned to the planner for an invalid locator."""
    diagnostic: Dict[str, Any] = {"status": result.status, "locator": locator.to_dict()}
    if result.status == AMBIGUOUS:
        diagnostic["match_count"] = len(result.matches)
        diagnostic["candidates"] = [describe_node(nodes, i, full_class) for i in result.matches[:max_items]]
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
        diagnostic["closest"] = [describe_node(nodes, i, full_class) for _, i in scored[:max_items]]
        diagnostic["hint"] = ("No element matches. Use only attribute values that occur on the "
                              "current screen.")
    elif result.status == FOUND and not result.actionable:
        diagnostic["status"] = "not_actionable"
        diagnostic["element"] = describe_node(nodes, result.matches[0], full_class)
        diagnostic["hint"] = "The only match is disabled or has empty bounds."
    return diagnostic


def _flat_values(locator: Locator) -> List[str]:
    values = list(locator.own_criteria().values()) + list(locator.contains_criteria().values())
    for inner in locator.descendants():
        values.extend(_flat_values(inner))
    if locator.has_parent is not None:
        values.extend(_flat_values(locator.has_parent))
    return values

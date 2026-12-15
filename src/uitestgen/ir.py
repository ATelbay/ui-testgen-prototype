"""Test IR: a runner-independent description of a UI test scenario.

A document has a header (scenario id, app package) and an ordered list of
steps. Each step keeps the sentence of the scenario it came from (``say``)
next to its formal form, so that every emitted statement can be traced back
to the scenario. Version 1 supports the step types below.
"""
from dataclasses import dataclass, field
import json
from typing import Any, Dict, List, Optional

from .locator import Locator, LocatorError

IR_VERSION = 1
STEP_TYPES = ("tap", "replace_text", "assert_visible", "assert_text", "back")
_NEEDS_TARGET = {"tap", "replace_text", "assert_visible", "assert_text"}
_NEEDS_VALUE = {"replace_text", "assert_text"}


class IRError(ValueError):
    """Raised for a malformed IR document or step."""


@dataclass(frozen=True)
class Step:
    type: str
    say: str
    target: Optional[Locator] = None
    value: Optional[str] = None

    def __post_init__(self) -> None:
        if self.type not in STEP_TYPES:
            raise IRError("unknown step type {!r}; allowed: {}".format(self.type, ", ".join(STEP_TYPES)))
        if self.type in _NEEDS_TARGET and self.target is None:
            raise IRError("step {!r} needs a target locator".format(self.type))
        if self.type not in _NEEDS_TARGET and self.target is not None:
            raise IRError("step {!r} takes no target".format(self.type))
        if self.type in _NEEDS_VALUE and not isinstance(self.value, str):
            raise IRError("step {!r} needs a string value".format(self.type))
        if self.type not in _NEEDS_VALUE and self.value is not None:
            raise IRError("step {!r} takes no value".format(self.type))

    @classmethod
    def from_dict(cls, data: Any) -> "Step":
        if not isinstance(data, dict):
            raise IRError("step must be a JSON object")
        unknown = set(data) - {"type", "say", "target", "value"}
        if unknown:
            raise IRError("unknown step keys: {}".format(sorted(unknown)))
        try:
            target = Locator.from_dict(data["target"]) if data.get("target") is not None else None
        except LocatorError as exc:
            raise IRError("invalid target: {}".format(exc)) from exc
        return cls(type=data.get("type"), say=str(data.get("say", "")),
                   target=target, value=data.get("value"))

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {"say": self.say, "type": self.type}
        if self.target is not None:
            result["target"] = self.target.to_dict()
        if self.value is not None:
            result["value"] = self.value
        return result


@dataclass
class TestIR:
    scenario_id: str
    app: str
    steps: List[Step] = field(default_factory=list)

    __test__ = False  # not a unittest class

    @classmethod
    def from_dict(cls, data: Any) -> "TestIR":
        if not isinstance(data, dict):
            raise IRError("IR document must be a JSON object")
        steps = [Step.from_dict(s) for s in data.get("steps", [])]
        return cls(scenario_id=str(data.get("scenario_id", "")), app=str(data.get("app", "")),
                   steps=steps)

    def to_dict(self) -> Dict[str, Any]:
        return {"ir_version": IR_VERSION, "scenario_id": self.scenario_id, "app": self.app,
                "steps": [s.to_dict() for s in self.steps]}

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

    @classmethod
    def from_json(cls, text: str) -> "TestIR":
        return cls.from_dict(json.loads(text))

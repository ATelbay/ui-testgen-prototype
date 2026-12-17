"""Test IR: a runner-independent description of a UI test scenario.

A document has a header (scenario id, app package) and an ordered list of
steps. Each step keeps the sentence of the scenario it came from (``say``)
next to its formal form, so that every emitted statement can be traced back
to the scenario.

Version 2 adds:

* ``checkpoints`` in the header: one entry per expected result of the scenario,
  with an id (E1, E2, ...) and the expected result in words;
* on assertion steps, ``checkpoint`` (the id the assertion covers) and ``kind``:
  ``result`` (the default -- the assertion checks the effect of the preceding action and
  must not already hold before it) or ``invariant`` (a state that is expected to hold
  both before and after, e.g. "the chat is still open");
* the step type ``assert_absent`` (the target must disappear / not be shown);
* structural locators (see ``locator.py``).

Version 1 documents are read unchanged and written back as version 1.
"""
from dataclasses import dataclass, field
import json
from typing import Any, Dict, List, Optional

from .locator import Locator, LocatorError

IR_VERSION = 2
STEP_TYPES = ("tap", "replace_text", "assert_visible", "assert_text", "assert_absent", "back")
ASSERT_TYPES = {"assert_visible", "assert_text", "assert_absent"}
ACTION_TYPES = {"tap", "replace_text", "back"}
_NEEDS_TARGET = {"tap", "replace_text", "assert_visible", "assert_text", "assert_absent"}
_NEEDS_VALUE = {"replace_text", "assert_text"}
KINDS = ("result", "invariant")


class IRError(ValueError):
    """Raised for a malformed IR document or step."""


@dataclass(frozen=True)
class Step:
    type: str
    say: str
    target: Optional[Locator] = None
    value: Optional[str] = None
    checkpoint: Optional[str] = None
    kind: Optional[str] = None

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
        if self.type not in ASSERT_TYPES and (self.checkpoint is not None or self.kind is not None):
            raise IRError("only assertion steps take checkpoint and kind")
        if self.kind is not None and self.kind not in KINDS:
            raise IRError("kind must be one of {}".format(", ".join(KINDS)))
        if self.checkpoint is not None and (not isinstance(self.checkpoint, str) or not self.checkpoint):
            raise IRError("checkpoint must be a non-empty string id")

    @property
    def is_assertion(self) -> bool:
        return self.type in ASSERT_TYPES

    @property
    def effective_kind(self) -> str:
        return self.kind or "result"

    def is_v1(self) -> bool:
        return (self.type != "assert_absent" and self.checkpoint is None and self.kind is None
                and (self.target is None or self.target.is_v1()))

    @classmethod
    def from_dict(cls, data: Any) -> "Step":
        if not isinstance(data, dict):
            raise IRError("step must be a JSON object")
        unknown = set(data) - {"type", "say", "target", "value", "checkpoint", "kind"}
        if unknown:
            raise IRError("unknown step keys: {}".format(sorted(unknown)))
        try:
            target = Locator.from_dict(data["target"]) if data.get("target") is not None else None
        except LocatorError as exc:
            raise IRError("invalid target: {}".format(exc)) from exc
        return cls(type=data.get("type"), say=str(data.get("say", "")), target=target,
                   value=data.get("value"), checkpoint=data.get("checkpoint"), kind=data.get("kind"))

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {"say": self.say, "type": self.type}
        if self.target is not None:
            result["target"] = self.target.to_dict()
        if self.value is not None:
            result["value"] = self.value
        if self.checkpoint is not None:
            result["checkpoint"] = self.checkpoint
        if self.kind is not None:
            result["kind"] = self.kind
        return result


@dataclass(frozen=True)
class Checkpoint:
    id: str
    expected: str

    def to_dict(self) -> Dict[str, str]:
        return {"id": self.id, "expected": self.expected}


def checkpoints_from_expected(expected: List[str]) -> List[Checkpoint]:
    """E1, E2, ... for the expected results of a scenario, in order."""
    return [Checkpoint("E{}".format(i), text) for i, text in enumerate(expected, 1)]


@dataclass
class TestIR:
    scenario_id: str
    app: str
    steps: List[Step] = field(default_factory=list)
    checkpoints: List[Checkpoint] = field(default_factory=list)
    version: int = IR_VERSION

    __test__ = False  # not a unittest class

    def uncovered(self) -> List[str]:
        """Checkpoint ids that no assertion step covers."""
        covered = {s.checkpoint for s in self.steps if s.is_assertion and s.checkpoint}
        return [c.id for c in self.checkpoints if c.id not in covered]

    def unknown_checkpoint_refs(self) -> List[str]:
        ids = {c.id for c in self.checkpoints}
        return sorted({s.checkpoint for s in self.steps if s.checkpoint and s.checkpoint not in ids})

    @classmethod
    def from_dict(cls, data: Any) -> "TestIR":
        if not isinstance(data, dict):
            raise IRError("IR document must be a JSON object")
        steps = [Step.from_dict(s) for s in data.get("steps", [])]
        checkpoints = [Checkpoint(str(c["id"]), str(c.get("expected", "")))
                       for c in data.get("checkpoints", [])]
        return cls(scenario_id=str(data.get("scenario_id", "")), app=str(data.get("app", "")),
                   steps=steps, checkpoints=checkpoints, version=int(data.get("ir_version", 1)))

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {"ir_version": self.version, "scenario_id": self.scenario_id,
                                  "app": self.app}
        if self.checkpoints:
            result["checkpoints"] = [c.to_dict() for c in self.checkpoints]
        result["steps"] = [s.to_dict() for s in self.steps]
        return result

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

    @classmethod
    def from_json(cls, text: str) -> "TestIR":
        return cls.from_dict(json.loads(text))

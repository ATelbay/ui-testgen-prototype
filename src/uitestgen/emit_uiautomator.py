"""Deterministic emitter: validated Test IR -> UIAutomator test class (Kotlin).

The translation follows Table 1 of the IHCAIS 2026 paper. Every lookup
requires exactly one match (``UiChecks.one``); ``assert_visible`` also
requires non-empty visible bounds. Each statement is preceded by a comment
with the scenario sentence it came from.
"""
import re
from typing import List, Optional

from .ir import Step, TestIR
from .locator import Locator

PACKAGE = "org.uitestgen.harness.generated"

_BY_METHOD = (("resource_id", "res"), ("text", "text"), ("content_desc", "desc"),
              ("class_name", "clazz"))


def kotlin_string(value: str) -> str:
    escaped = (value.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$")
               .replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t"))
    return '"{}"'.format(escaped)


_CONTAINS_METHOD = (("text_contains", "textContains"), ("content_desc_contains", "descContains"))


def selector_code(locator: Locator, package: Optional[str] = None) -> str:
    """BySelector expression for a locator; ``package`` adds ``pkg`` to the outer selector (IR v2)."""
    calls: List[str] = []
    if package is not None:
        calls.append("pkg({})".format(kotlin_string(package)))
    for field, method in _BY_METHOD:
        value = getattr(locator, field)
        if value is not None:
            calls.append("{}({})".format(method, kotlin_string(value)))
    for field, method in _CONTAINS_METHOD:
        value = getattr(locator, field)
        if value is not None:
            calls.append("{}({})".format(method, kotlin_string(value)))
    if locator.clickable is not None:
        calls.append("clickable({})".format("true" if locator.clickable else "false"))
    for inner in locator.descendants():
        calls.append("hasDescendant({})".format(selector_code(inner)))
    if locator.has_parent is not None:
        calls.append("hasParent({})".format(selector_code(locator.has_parent)))
    return "By." + ".".join(calls)


def _comment(text: str) -> str:
    return "// " + " ".join(text.split()) if text.strip() else "//"


def step_code(step: Step) -> List[str]:
    lines = [_comment(step.say)]
    if step.type == "tap":
        lines += ["one(device, {}).click()".format(selector_code(step.target)),
                  "device.waitForIdle()"]
    elif step.type == "replace_text":
        lines += ["one(device, {}).text = {}".format(selector_code(step.target),
                                                     kotlin_string(step.value)),
                  "device.waitForIdle()"]
    elif step.type == "assert_visible":
        lines.append("assertVisible(device, {})".format(selector_code(step.target)))
    elif step.type == "assert_text":
        lines.append("assertText(device, {}, {})".format(selector_code(step.target),
                                                         kotlin_string(step.value)))
    elif step.type == "back":
        lines += ["device.pressBack()", "device.waitForIdle()"]
    return lines


def step_code_v2(step: Step, app: str) -> List[str]:
    """IR v2: package-scoped selectors, stale-safe actions, checkpoint ids in comments."""
    tag = "[{}] ".format(step.checkpoint) if step.checkpoint else ""
    if step.is_assertion and step.effective_kind == "invariant":
        tag += "(invariant) "
    lines = [_comment(tag + step.say)]
    sel = selector_code(step.target, app) if step.target is not None else None
    if step.type == "tap":
        lines += ["click(device, {})".format(sel), "device.waitForIdle()"]
    elif step.type == "replace_text":
        lines += ["replaceText(device, {}, {})".format(sel, kotlin_string(step.value)),
                  "device.waitForIdle()"]
    elif step.type == "assert_visible":
        lines.append("assertVisible(device, {})".format(sel))
    elif step.type == "assert_text":
        lines.append("assertText(device, {}, {})".format(sel, kotlin_string(step.value)))
    elif step.type == "assert_absent":
        lines.append("assertAbsent(device, {})".format(sel))
    elif step.type == "back":
        lines += ["device.pressBack()", "device.waitForIdle()"]
    return lines


def class_name_for(identifier: str) -> str:
    """A valid Kotlin class name derived from a run identifier."""
    name = re.sub(r"[^0-9A-Za-z]+", "_", identifier).strip("_")
    if not name or name[0].isdigit():
        name = "T_" + name
    return name[0].upper() + name[1:]


_IMPORTS_V1 = """import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one"""
_IMPORTS_V2 = """import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText"""


def emit(ir: TestIR, class_name: str, package: str = PACKAGE) -> str:
    """Kotlin class for the IR; version 1 documents are emitted exactly as in the NIRM 3 pilot."""
    body: List[str] = []
    for step in ir.steps:
        body.extend(step_code(step) if ir.version < 2 else step_code_v2(step, ir.app))
    indented = "\n".join("        " + line for line in body)
    imports = _IMPORTS_V1 if ir.version < 2 else _IMPORTS_V2
    return """package {package}

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
{imports}

/** Generated from Test IR, scenario {scenario}. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class {cls} {{
    @Test
    fun scenario() {{
        val device = AppLauncher.launch({app})
{body}
    }}
}}
""".format(package=package, scenario=ir.scenario_id, cls=class_name,
           app=kotlin_string(ir.app), body=indented, imports=imports)

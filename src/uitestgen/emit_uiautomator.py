"""Deterministic emitter: validated Test IR -> UIAutomator test class (Kotlin).

The translation follows Table 1 of the IHCAIS 2026 paper. Every lookup
requires exactly one match (``UiChecks.one``); ``assert_visible`` also
requires non-empty visible bounds. Each statement is preceded by a comment
with the scenario sentence it came from.
"""
import re
from typing import List

from .ir import Step, TestIR
from .locator import Locator

PACKAGE = "org.uitestgen.harness.generated"

_BY_METHOD = (("resource_id", "res"), ("text", "text"), ("content_desc", "desc"),
              ("class_name", "clazz"))


def kotlin_string(value: str) -> str:
    escaped = (value.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$")
               .replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t"))
    return '"{}"'.format(escaped)


def selector_code(locator: Locator) -> str:
    """BySelector expression for a locator."""
    calls: List[str] = []
    for field, method in _BY_METHOD:
        value = getattr(locator, field)
        if value is not None:
            calls.append("{}({})".format(method, kotlin_string(value)))
    if locator.clickable is not None:
        calls.append("clickable({})".format("true" if locator.clickable else "false"))
    if locator.has_descendant is not None:
        calls.append("hasDescendant({})".format(selector_code(locator.has_descendant)))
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


def class_name_for(identifier: str) -> str:
    """A valid Kotlin class name derived from a run identifier."""
    name = re.sub(r"[^0-9A-Za-z]+", "_", identifier).strip("_")
    if not name or name[0].isdigit():
        name = "T_" + name
    return name[0].upper() + name[1:]


def emit(ir: TestIR, class_name: str, package: str = PACKAGE) -> str:
    body: List[str] = []
    for step in ir.steps:
        body.extend(step_code(step))
    indented = "\n".join("        " + line for line in body)
    return """package {package}

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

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
           app=kotlin_string(ir.app), body=indented)

import json
import unittest

from tests import ROOT
from uitestgen.emit_uiautomator import class_name_for, emit, kotlin_string, selector_code
from uitestgen.ir import IRError, Step, TestIR
from uitestgen.locator import Locator, LocatorError, diagnose, match_set, resolve
from uitestgen.snapshot import load_snapshot
from uitestgen.validator import ABSENT, AMBIGUOUS, FOUND, IndexedValidator, NaiveValidator

INBOX = ROOT / "data" / "reply_snapshots" / "inbox.xml"


class LocatorTest(unittest.TestCase):
    """Label anchors and outer constraints on a real Compose screen (Reply inbox)."""

    def setUp(self):
        self.nodes = load_snapshot(INBOX)

    def resolve(self, data):
        results = {cls.name: resolve(self.nodes, cls(self.nodes), Locator.from_dict(data))
                   for cls in (NaiveValidator, IndexedValidator)}
        self.assertEqual(results["naive"], results["indexed"])
        return results["indexed"]

    def test_label_anchor_finds_the_clickable_row(self):
        result = self.resolve({"clickable": True, "has_descendant": {"text": "Brunch this weekend?"}})
        self.assertEqual(result.status, FOUND)
        row = self.nodes[result.matches[0]]
        self.assertTrue(row.clickable)
        self.assertTrue(result.is_valid)

    def test_label_itself_is_not_clickable(self):
        result = self.resolve({"text": "Brunch this weekend?", "clickable": True})
        self.assertEqual(result.status, ABSENT)

    def test_repeated_description_is_ambiguous(self):
        self.assertEqual(self.resolve({"content_desc": "Favorite"}).status, AMBIGUOUS)

    def test_anchor_includes_every_clickable_ancestor(self):
        # The star button and the email row both contain the "Favorite" icon.
        result = self.resolve({"clickable": True, "has_descendant": {"content_desc": "Favorite"}})
        self.assertEqual(result.status, AMBIGUOUS)
        self.assertEqual(len(result.matches), 8)

    def test_absent_locator_diagnostic_lists_close_values(self):
        locator = Locator.from_dict({"text": "Brunch this weekend"})
        validator = IndexedValidator(self.nodes)
        result = resolve(self.nodes, validator, locator)
        self.assertEqual(result.status, ABSENT)
        closest = diagnose(self.nodes, validator, locator, result)["closest"]
        self.assertTrue(any(c.get("text") == "Brunch this weekend?" for c in closest))

    def test_ambiguous_diagnostic_lists_candidates_with_labels(self):
        locator = Locator.from_dict({"clickable": True, "has_descendant": {"content_desc": "Favorite"}})
        validator = IndexedValidator(self.nodes)
        info = diagnose(self.nodes, validator, locator, resolve(self.nodes, validator, locator))
        self.assertEqual(info["match_count"], 8)
        self.assertTrue(all("labels_inside" in c for c in info["candidates"]))

    def test_malformed_locators_are_rejected(self):
        for bad in ({}, {"txt": "a"}, {"text": ""}, {"clickable": "yes"},
                    {"has_descendant": {"has_descendant": {"has_descendant": {"text": "a"}}}},
                    {"has_descendants": []}, {"text_contains": ""}):
            with self.subTest(bad=bad), self.assertRaises(LocatorError):
                Locator.from_dict(bad)

    def test_round_trip(self):
        data = {"clickable": True, "has_descendant": {"content_desc": "Back"}}
        self.assertEqual(Locator.from_dict(data).to_dict(), data)


class IRTest(unittest.TestCase):
    def test_step_contract(self):
        with self.assertRaises(IRError):
            Step(type="tap", say="x")
        with self.assertRaises(IRError):
            Step(type="back", say="x", target=Locator(text="a"))
        with self.assertRaises(IRError):
            Step(type="assert_text", say="x", target=Locator(text="a"))
        with self.assertRaises(IRError):
            Step(type="swipe", say="x")

    def test_json_round_trip(self):
        path = ROOT / "data" / "pilot" / "debug" / "reply_debug_ir.json"
        ir = TestIR.from_json(path.read_text(encoding="utf-8"))
        self.assertEqual(TestIR.from_json(ir.to_json()).to_dict(), ir.to_dict())
        self.assertEqual(json.loads(ir.to_json())["ir_version"], 1)


class EmitterTest(unittest.TestCase):
    def test_selector_code(self):
        locator = Locator.from_dict({"clickable": True, "has_descendant": {"text": "Sound & vibration"}})
        self.assertEqual(selector_code(locator),
                         'By.clickable(true).hasDescendant(By.text("Sound & vibration"))')
        self.assertEqual(selector_code(Locator(resource_id="a:id/b", text="T")),
                         'By.res("a:id/b").text("T")')

    def test_kotlin_string_escapes(self):
        self.assertEqual(kotlin_string('a "b" $c\n\\'), '"a \\"b\\" \\$c\\n\\\\"')

    def test_emit_contains_every_step_with_its_sentence(self):
        ir = TestIR(scenario_id="s", app="com.example.reply", steps=[
            Step("tap", "Open it", Locator(text="Go")),
            Step("replace_text", "Type", Locator(class_name="android.widget.EditText"), "hi"),
            Step("assert_text", "Check", Locator(text="hi"), "hi"),
            Step("back", "Back")], version=1)
        source = emit(ir, class_name_for("C-opus 1"))
        self.assertIn("class C_opus_1 {", source)
        for fragment in ("// Open it", 'one(device, By.text("Go")).click()',
                         'one(device, By.clazz("android.widget.EditText")).text = "hi"',
                         'assertText(device, By.text("hi"), "hi")', "device.pressBack()",
                         'AppLauncher.launch("com.example.reply")'):
            self.assertIn(fragment, source)


if __name__ == "__main__":
    unittest.main()

import json
import unittest

from tests import ROOT
from uitestgen import oracle
from uitestgen.device import Snapshot
from uitestgen.emit_uiautomator import emit, selector_code
from uitestgen.ir import IRError, Step, TestIR, checkpoints_from_expected
from uitestgen.llm import LLMCall
from uitestgen.locator import Locator, match_set, resolve
from uitestgen.planner2 import Scenario2, describe_screen_v3, generate2
from uitestgen.snapshot import load_snapshot, parse_hierarchy
from uitestgen.validator import ABSENT, AMBIGUOUS, FOUND, IndexedValidator, NaiveValidator

REPLY = ROOT / "data" / "reply_snapshots"
PKG = "com.example.reply"


def resolve_both(nodes, data, package=None):
    loc = Locator.from_dict(data)
    a = resolve(nodes, NaiveValidator(nodes), loc, package)
    b = resolve(nodes, IndexedValidator(nodes), loc, package)
    assert a == b, (a, b)
    return a


class StructuralLocatorTest(unittest.TestCase):
    def setUp(self):
        self.inbox = load_snapshot(REPLY / "inbox.xml")
        self.thread = load_snapshot(REPLY / "thread.xml")

    def test_subject_text_alone_is_ambiguous_in_thread(self):
        self.assertEqual(resolve_both(self.thread, {"text": "Brunch this weekend?"}).status, AMBIGUOUS)

    def test_parent_group_distinguishes_thread_header(self):
        result = resolve_both(self.thread, {"text": "Brunch this weekend?",
                                            "has_parent": {"has_descendant": {"text_contains": "Messages"}}})
        self.assertEqual(result.status, FOUND)
        header = self.thread[result.matches[0]]
        self.assertLess(header.bounds[1], 300)  # at the top of the screen

    def test_substring_match(self):
        self.assertEqual(resolve_both(self.thread, {"text_contains": "Messages"}).status, FOUND)
        self.assertEqual(resolve_both(self.inbox, {"content_desc_contains": "Ali"}).status, FOUND)

    def test_star_of_one_card_via_parent(self):
        result = resolve_both(self.inbox, {
            "clickable": True, "has_descendant": {"content_desc": "Favorite"},
            "has_parent": {"clickable": True, "has_descendant": {"text": "Brunch this weekend?"}}})
        self.assertEqual(result.status, FOUND)
        star = self.inbox[result.matches[0]]
        self.assertGreater(star.bounds[0], 800)  # the star button on the right of the card

    def test_several_descendants(self):
        result = resolve_both(self.inbox, {"clickable": True,
                                           "has_descendants": [{"text": "Ali"}, {"text": "Brunch this weekend?"}]})
        self.assertEqual(result.status, FOUND)

    def test_package_scope(self):
        self.assertEqual(resolve_both(self.inbox, {"text": "Ali"}, package="org.other").status, ABSENT)
        self.assertEqual(resolve_both(self.inbox, {"text": "Ali"}, package=PKG).status, FOUND)

    def test_round_trip_and_v1_flag(self):
        data = {"text": "x", "has_parent": {"has_descendants": [{"text_contains": "y"}]}}
        loc = Locator.from_dict(data)
        self.assertEqual(loc.to_dict(), data)
        self.assertFalse(loc.is_v1())
        self.assertTrue(Locator.from_dict({"clickable": True, "has_descendant": {"text": "a"}}).is_v1())


class OracleTest(unittest.TestCase):
    def setUp(self):
        self.before = load_snapshot(REPLY / "inbox.xml")   # before tapping the email

    def test_subject_already_shown_before_is_non_discriminating(self):
        step = Step("assert_visible", "thread opened", Locator(text="Brunch this weekend?"), checkpoint="E1")
        self.assertIsNotNone(oracle.non_discriminating(self.before, step, PKG))

    def test_header_with_message_count_discriminates(self):
        step = Step("assert_visible", "thread opened",
                    Locator.from_dict({"text": "Brunch this weekend?",
                                       "has_parent": {"has_descendant": {"text_contains": "Messages"}}}))
        self.assertIsNone(oracle.non_discriminating(self.before, step, PKG))

    def test_invariant_is_exempt(self):
        step = Step("assert_visible", "still there", Locator(text="Brunch this weekend?"), kind="invariant")
        self.assertIsNone(oracle.non_discriminating(self.before, step, PKG))

    def test_assert_absent(self):
        gone = Step("assert_absent", "inbox left", Locator(text="Package shipped!"))
        self.assertIsNone(oracle.non_discriminating(self.before, gone, PKG))  # was shown before
        never = Step("assert_absent", "x", Locator(text="Nothing like this"))
        self.assertIsNotNone(oracle.non_discriminating(self.before, never, PKG))  # absent before too

    def test_assert_text_compares_value(self):
        step = Step("assert_text", "t", Locator(text_contains="Brunch"), "Brunch this weekend?")
        self.assertTrue(oracle.holds(self.before, step, PKG))
        other = Step("assert_text", "t", Locator(text_contains="Brunch"), "Something else")
        self.assertFalse(oracle.holds(self.before, other, PKG))


class IRv2Test(unittest.TestCase):
    def test_checkpoint_rules(self):
        with self.assertRaises(IRError):
            Step("tap", "x", Locator(text="a"), checkpoint="E1")
        with self.assertRaises(IRError):
            Step("assert_visible", "x", Locator(text="a"), kind="maybe")
        with self.assertRaises(IRError):
            Step("assert_absent", "x")
        cps = checkpoints_from_expected(["a", "b"])
        ir = TestIR("s", PKG, [Step("assert_visible", "x", Locator(text="a"), checkpoint="E1"),
                               Step("assert_visible", "y", Locator(text="b"), checkpoint="E9")], cps)
        self.assertEqual(ir.uncovered(), ["E2"])
        self.assertEqual(ir.unknown_checkpoint_refs(), ["E9"])
        again = TestIR.from_json(ir.to_json())
        self.assertEqual(again.to_dict(), ir.to_dict())
        self.assertEqual(again.version, 2)

    def test_v1_documents_stay_v1(self):
        path = ROOT / "data" / "pilot" / "debug" / "reply_debug_ir.json"
        ir = TestIR.from_json(path.read_text(encoding="utf-8"))
        self.assertEqual(ir.version, 1)
        self.assertEqual(json.loads(ir.to_json())["ir_version"], 1)


class EmitterV2Test(unittest.TestCase):
    def test_selector_code(self):
        loc = Locator.from_dict({"text": "T", "has_parent": {"has_descendant": {"text_contains": "Messages"}}})
        self.assertEqual(selector_code(loc, PKG),
                         'By.pkg("com.example.reply").text("T").hasParent(By.hasDescendant(By.textContains("Messages")))')
        loc = Locator.from_dict({"clickable": True, "has_descendants": [{"text": "a"}, {"content_desc_contains": "b"}]})
        self.assertEqual(selector_code(loc),
                         'By.clickable(true).hasDescendant(By.text("a")).hasDescendant(By.descContains("b"))')

    def test_emit_v2(self):
        ir = TestIR("s", PKG, [
            Step("tap", "Open it", Locator(text="Go")),
            Step("replace_text", "Type", Locator(class_name="android.widget.EditText"), "hi"),
            Step("assert_visible", "Shown", Locator(text="hi", class_name="android.widget.TextView"), checkpoint="E1"),
            Step("assert_absent", "Gone", Locator(text="Draft"), checkpoint="E2"),
            Step("assert_visible", "Still open", Locator(text="Chat"), checkpoint="E3", kind="invariant")],
            checkpoints_from_expected(["a", "b", "c"]))
        source = emit(ir, "V2")
        for fragment in ('click(device, By.pkg("com.example.reply").text("Go"))',
                         'replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText"), "hi")',
                         "// [E1] Shown", 'assertAbsent(device, By.pkg("com.example.reply").text("Draft"))',
                         "// [E3] (invariant) Still open", "import org.uitestgen.harness.UiChecks.click"):
            self.assertIn(fragment, source)

    def test_pilot_v1_tests_are_reproduced(self):
        for path in sorted((ROOT / "results" / "pilot" / "runs").glob("*__C__*/generation.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            if data["status"] != "completed":
                continue
            kt = next(path.parent.glob("*.kt"))
            with self.subTest(run=path.parent.name):
                self.assertEqual(emit(TestIR.from_dict(data["ir"]), kt.stem), kt.read_text(encoding="utf-8"))


class DescribeScreenV3Test(unittest.TestCase):
    def test_header_container_is_a_group(self):
        nodes = load_snapshot(REPLY / "thread.xml")
        lines = describe_screen_v3(nodes, PKG).splitlines()
        header = [l for l in lines if "group" in l and l.strip().startswith("[13]")]
        self.assertEqual(len(header), 1)
        self.assertTrue(all('class_name="' in l for l in lines))


class FakeDevice:
    """Screens switch on taps according to ``transitions``: {(screen, tapped node index): next screen}."""

    def __init__(self, screens, start, transitions):
        self.screens = {k: load_snapshot(v) for k, v in screens.items()}
        self.state, self.transitions, self.actions = start, transitions, []

    def reset_app(self, package):
        pass

    def launch(self, package):
        pass

    def snapshot(self):
        return Snapshot("", self.screens[self.state], 0.0)

    def tap_node(self, node):
        self.actions.append(("tap", node.index))
        self.state = self.transitions.get((self.state, node.index), self.state)

    def replace_text(self, node, text):
        self.actions.append(("text", node.index, text))

    def back(self):
        self.actions.append(("back",))


def scripted(replies):
    replies = list(replies)

    def complete(provider, prompt):
        text = json.dumps(replies.pop(0))
        return LLMCall(provider, "fake", True, text, 0.0, {})
    complete.remaining = replies
    return complete


class PlannerV2LoopTest(unittest.TestCase):
    def scenario(self):
        return Scenario2("open_email", "Reply", PKG, "Open the email 'Brunch this weekend?'.",
                         checkpoints_from_expected(["The thread 'Brunch this weekend?' is open."]))

    def device(self):
        inbox = load_snapshot(REPLY / "inbox.xml")
        card = resolve(inbox, IndexedValidator(inbox),
                       Locator.from_dict({"clickable": True, "has_descendant": {"text": "Brunch this weekend?"}})).matches[0]
        return FakeDevice({"inbox": REPLY / "inbox.xml", "thread": REPLY / "thread.xml"}, "inbox",
                          {("inbox", card): "thread"})

    def test_c2_rejects_weak_assertion_and_early_done(self):
        replies = [
            {"done": True},  # nothing asserted yet -> rejected
            {"step": {"say": "open", "type": "tap",
                      "target": {"clickable": True, "has_descendant": {"text": "Brunch this weekend?"}}}},
            {"step": {"say": "open", "type": "assert_visible", "checkpoint": "E1",
                      "target": {"text": "Brunch this weekend?"}}},           # ambiguous in thread
            {"step": {"say": "open", "type": "assert_visible", "checkpoint": "E1",
                      "target": {"text": "Brunch this weekend?", "clickable": False,
                                 "has_parent": {"has_descendant": {"text": "Ali"}}}}},  # held before (inbox card)
            {"step": {"say": "open", "type": "assert_visible", "checkpoint": "E1",
                      "target": {"text": "Brunch this weekend?",
                                 "has_parent": {"has_descendant": {"text_contains": "Messages"}}}}},
            {"done": True},
        ]
        result = generate2(self.device(), self.scenario(), "fake", "C2", settle_s=0, complete=scripted(replies))
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.rejected["done_rejected"], 1)
        self.assertEqual(result.rejected["invalid"], 1)
        self.assertEqual(result.rejected["non_discriminating"], 1)
        ir = TestIR.from_dict(result.ir)
        self.assertEqual(ir.uncovered(), [])
        self.assertIn("has_parent", ir.steps[-1].target.to_dict())

    def test_b2_accepts_weak_assertion(self):
        replies = [
            {"step": {"say": "open", "type": "tap",
                      "target": {"clickable": True, "has_descendant": {"text": "Brunch this weekend?"}}}},
            {"step": {"say": "open", "type": "assert_visible", "checkpoint": "E1",
                      "target": {"text": "Brunch this weekend?"}}},
            {"done": True},
        ]
        result = generate2(self.device(), self.scenario(), "fake", "B2", settle_s=0, complete=scripted(replies))
        self.assertEqual(result.status, "completed")
        self.assertEqual(TestIR.from_dict(result.ir).steps[-1].target.to_dict(), {"text": "Brunch this weekend?"})

    def test_expected_value_is_locked_within_a_step(self):
        replies = [
            {"step": {"say": "t", "type": "assert_text", "checkpoint": "E1",
                      "target": {"text": "Package shipped!", "clickable": True}, "value": "Package shipped!"}},
            {"step": {"say": "t", "type": "assert_text", "checkpoint": "E1",
                      "target": {"text": "Brunch this weekend?"}, "value": "Brunch this weekend?"}},
            {"step": {"say": "t", "type": "assert_text", "checkpoint": "E1",
                      "target": {"text": "Package shipped!"}, "value": "Package shipped!"}},
            {"done": True},
        ]
        result = generate2(self.device(), self.scenario(), "fake", "C2", settle_s=0, complete=scripted(replies))
        self.assertEqual(result.rejected["value_changed"], 1)
        self.assertEqual(result.status, "completed")


if __name__ == "__main__":
    unittest.main()

import unittest

from uitestgen import repair
from uitestgen.ir import Step, TestIR
from uitestgen.locator import Locator
from uitestgen.snapshot import UiNode


def node(i, parent, cls, text="", desc="", clickable=False, bounds=(0, 0, 10, 10), package="p"):
    return UiNode(i, parent, 0 if parent is None else 1, cls, package, "", text, desc, clickable, True, bounds)


OLD = [node(0, None, "android.view.View", bounds=(0, 0, 200, 200)),
       node(1, 0, "android.view.View", clickable=True, bounds=(0, 0, 100, 50)),
       node(2, 1, "android.widget.TextView", "CLOSE", bounds=(10, 10, 90, 40)),
       node(3, 0, "android.widget.TextView", "7 Messages", bounds=(0, 60, 100, 80))]
NEW = [node(0, None, "android.view.View", bounds=(0, 0, 200, 200)),
       node(1, 0, "android.view.View", clickable=True, bounds=(0, 0, 100, 50)),
       node(2, 1, "android.widget.TextView", "Close", bounds=(15, 10, 85, 40)),
       node(3, 0, "android.widget.TextView", "7 messages", bounds=(0, 60, 95, 80))]


class RepairTest(unittest.TestCase):
    def test_rename_map_from_paired_elements(self):
        pairs = repair.pair_nodes(OLD, NEW, "p")
        self.assertEqual(pairs, {0: 0, 1: 1, 2: 2, 3: 3})
        self.assertEqual(repair.rename_map(OLD, NEW, pairs), {"CLOSE": "Close", "7 Messages": "7 messages"})

    def test_apply_map_to_nested_and_contains(self):
        mapping = {"CLOSE": "Close", "7 Messages": "7 messages"}
        loc = Locator.from_dict({"clickable": True, "has_descendant": {"text": "CLOSE"}})
        self.assertEqual(repair.apply_map(loc, mapping).to_dict(), {"clickable": True, "has_descendant": {"text": "Close"}})
        self.assertEqual(repair.apply_map(Locator.from_dict({"text_contains": "Messages"}), mapping).to_dict(),
                         {"text_contains": "7 messages"})

    def test_other_package_is_not_paired(self):
        other = [node(0, None, "android.view.View", package="q", bounds=(0, 0, 200, 200))]
        self.assertEqual(repair.pair_nodes(other, NEW, "p"), {})

    def test_vacuous_assert_absent_is_a_trigger(self):
        step = Step("assert_absent", "thread closed", Locator.from_dict({"text": "7 Messages"}), checkpoint="E2")
        ok, reason, _ = repair.check_step(step, NEW, NEW, "p")  # absent before the action as well
        self.assertFalse(ok)
        self.assertEqual(reason, "vacuous")
        ok, reason, _ = repair.check_step(step, [n for n in OLD if n.text != "7 Messages"], OLD, "p")
        self.assertTrue(ok)

    def test_invariants(self):
        a = TestIR("s", "p", [Step("tap", "close", Locator.from_dict({"text": "CLOSE"}))], [])
        b = TestIR("s", "p", [Step("tap", "close", Locator.from_dict({"text": "Close"}))], [])
        c = TestIR("s", "p", [Step("back", "close")], [])
        self.assertTrue(repair.invariants_kept(a, b))
        self.assertFalse(repair.invariants_kept(a, c))

    def test_unpaired_element_is_not_paired_and_map_has_no_entry(self):
        # an element that moved far away is not paired, so no rename is derived for it
        moved = [n if n.index != 2 else node(2, 1, "android.widget.TextView", "Close", bounds=(500, 500, 580, 530))
                 for n in NEW]
        pairs = repair.pair_nodes(OLD, moved, "p")
        self.assertNotIn(2, pairs)
        self.assertNotIn("CLOSE", repair.rename_map(OLD, moved, pairs))

    def test_conflicting_renames_are_dropped(self):
        old = [node(0, None, "android.widget.TextView", "A", bounds=(0, 0, 10, 10)),
               node(1, None, "android.widget.TextView", "A", bounds=(0, 100, 10, 110))]
        new = [node(0, None, "android.widget.TextView", "B", bounds=(0, 0, 10, 10)),
               node(1, None, "android.widget.TextView", "C", bounds=(0, 100, 10, 110))]
        self.assertEqual(repair.rename_map(old, new, repair.pair_nodes(old, new, "p")), {})


if __name__ == "__main__":
    unittest.main()

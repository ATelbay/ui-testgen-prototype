"""Regression test for the locator-addressability analysis (IHCAIS 2026 paper, Table 3)."""
import importlib.util
import unittest

from tests import ROOT, SNAPSHOTS

_SPEC = importlib.util.spec_from_file_location(
    "addressability", ROOT / "analysis" / "addressability.py")
addressability = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(addressability)

# Clickable, own-attribute, label-anchor-only and neither, per stored screen.
EXPECTED = {
    "accessibility": (9, 1, 8, 0),
    "bluetooth": (4, 1, 3, 0),
    "date_time": (7, 1, 5, 1),
    "display": (10, 2, 8, 0),
    "security": (9, 4, 5, 0),
    "settings_main": (11, 1, 10, 0),
    "sound": (3, 1, 2, 0),
    "wifi": (11, 3, 6, 2),
}


class AddressabilityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.screens = {p.stem: addressability.analyze_snapshot(p)
                       for p in sorted(SNAPSHOTS.glob("*.xml"))}

    def test_counts_per_screen(self):
        self.assertEqual(set(self.screens), set(EXPECTED))
        for name, (actionable, own, label, none) in EXPECTED.items():
            with self.subTest(screen=name):
                s = self.screens[name]
                self.assertEqual(s["actionable"], actionable)
                self.assertEqual(s["addressable_by"],
                                 {"own": own, "label": label, "none": none})

    def test_unique_single_attributes_of_own_addressable_elements(self):
        total = {}
        for s in self.screens.values():
            for key, n in s["own_unique_single_attribute"].items():
                total[key] = total.get(key, 0) + n
        self.assertEqual(total, {"resource_id": 5, "text": 1, "content_desc": 11,
                                 "resource_id_and_content_desc": 2})


if __name__ == "__main__":
    unittest.main()

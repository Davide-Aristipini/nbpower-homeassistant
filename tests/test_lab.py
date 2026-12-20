import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from build_lab import samples


class LabTests(unittest.TestCase):
    def test_matrix_has_bounded_power_and_balanced_samples(self):
        day = list(samples())
        self.assertEqual(len(day), 24)
        for sample in day:
            self.assertEqual(sample["house"], sample["grid"] + sample["pv"] + sample["battery"])
            self.assertEqual(len(sample["plans"]), 9)
            for plan in sample["plans"].values():
                self.assertLessEqual(plan["power_w"], 5000)
                self.assertLessEqual(plan["current_a"] * 253, plan["power_w"] + 0.5)
                self.assertTrue(plan["current_a"] == 0 or plan["current_a"] >= 6)

    def test_presets(self):
        day = list(samples())
        self.assertEqual(day[2]["plans"]["6000:2000"]["power_w"], 2000)
        self.assertEqual(day[2]["plans"]["6000:0"]["current_a"], 0)
        self.assertEqual(day[12]["plans"]["6000:2000"]["current_a"], 19.44)
        self.assertEqual(day[19]["plans"]["6000:2000"]["reason"], "house_load_limit")

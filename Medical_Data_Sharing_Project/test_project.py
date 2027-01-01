"""Run with  python -m unittest -v"""
import copy
import unittest

import metrics
import scenarios
from data import INSTITUTIONS


class TestProject(unittest.TestCase):
    def test_original_data_unchanged(self):
        before = copy.deepcopy(INSTITUTIONS)
        for f in (scenarios.centralized, scenarios.limited, scenarios.results_only):
            f(INSTITUTIONS)
        self.assertEqual(before, INSTITUTIONS)

    def test_limited_sends_only_two_fields(self):
        for records in scenarios.limited(INSTITUTIONS).values():
            for r in records:
                self.assertEqual(set(r), {"pseudo_id", "test_result"})

    def test_aggregate(self):
        total, counts = scenarios.aggregate(scenarios.results_only(INSTITUTIONS))
        self.assertEqual(total, 6)
        self.assertEqual(counts, {"Diabetes": 2, "Anemia": 2, "Hypertension": 1, "Normal": 1})

    def test_volume_order(self):
        sizes = [metrics.total_volume(f(INSTITUTIONS)) for f in
                 (scenarios.centralized, scenarios.limited, scenarios.results_only)]
        self.assertEqual(sizes, sorted(sizes, reverse=True))

    def test_volume_counts_utf8_bytes(self):
        self.assertEqual(metrics.volume_bytes("é"), 4)

    def test_bad_data_rejected(self):
        bad = copy.deepcopy(INSTITUTIONS)
        del bad["Hospital A"][0]["age"]
        with self.assertRaises(ValueError):
            scenarios.validate(bad)
        with self.assertRaises(ValueError):
            scenarios.validate({})


if __name__ == "__main__":
    unittest.main()

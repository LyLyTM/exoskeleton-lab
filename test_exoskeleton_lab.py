"""Test kiểm chứng số học abstract arXiv:2612.46672."""
import unittest
from fractions import Fraction

import exoskeleton_lab as lab


class TestExoskeleton(unittest.TestCase):
    def test_retention(self):
        self.assertEqual(lab.retention_rate(), Fraction(29, 44))
        self.assertEqual(lab.dropped(), 15)

    def test_trials_per_session(self):
        self.assertEqual(lab.trials_per_session(), Fraction(3))

    def test_accuracy(self):
        self.assertEqual(lab.accuracy_per_condition(), Fraction(27, 29))
        self.assertEqual(lab.accuracy_both(), Fraction(26, 29))

    def test_error_structure(self):
        self.assertEqual(lab.error_structure(), (1, 2))

    def test_ba_difference_and_ci(self):
        self.assertAlmostEqual(float(lab.ba_difference_points()), -3.33)
        self.assertAlmostEqual(float(lab.ci_width_points()), 24.02)

    def test_auc_error_ratio(self):
        self.assertAlmostEqual(float(lab.auc_error_ratio()), 2.7658,
                               places=4)

    def test_we_confusion(self):
        self.assertEqual(lab.we_confusion(),
                         {"tp": 19, "fn": 0, "tn": 8, "fp": 2, "low": 10})
        self.assertEqual(lab.we_specificity(), Fraction(4, 5))
        self.assertEqual(lab.high_prevalence_we(), Fraction(19, 29))

    def test_we_ba_reconstructed(self):
        ba = (Fraction(1) + lab.we_specificity()) / 2
        self.assertEqual(ba, Fraction(9, 10))

    def test_respiration(self):
        r = lab.respiration_confusion()
        self.assertEqual((r["fn"], r["fp"], r["correct"]), (2, 1, 26))
        self.assertAlmostEqual(float(r["ba"]) * 100, 89.7368, places=4)

    def test_wo_ambiguity(self):
        self.assertEqual(lab.wo_confusion_possibilities(),
                         [(14, 15, 0, 2), (15, 14, 2, 0)])

    def test_wilson(self):
        lo, hi = lab.wilson_interval(27, 29)
        self.assertAlmostEqual(lo, 0.7804, places=4)
        self.assertAlmostEqual(hi, 0.9809, places=4)

    def test_sensitivity_lower(self):
        self.assertAlmostEqual(lab.sensitivity_lower_bound_19_of_19(),
                               0.8541, places=4)

    def test_dropped_bounds(self):
        self.assertEqual(lab.accuracy_bounds_if_dropped_counted(),
                         (Fraction(27, 44), Fraction(42, 44)))


if __name__ == "__main__":
    unittest.main()

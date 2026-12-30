import unittest

from exercises.measurement_demo import simulate
from exercises.memory_budget import statevector_bytes


class EducationalExerciseTests(unittest.TestCase):
    def test_ideal_parity(self):
        counts, observed, expected, se = simulate(100, 0.0, 123)
        self.assertEqual(sum(counts.values()), 100)
        self.assertEqual(counts["01"] + counts["10"], 0)
        self.assertEqual(observed, expected)
        self.assertEqual(se, 0.0)

    def test_known_readout_model(self):
        counts, observed, expected, se = simulate(10000, 0.02, 123)
        self.assertEqual(sum(counts.values()), 10000)
        self.assertAlmostEqual(expected, 0.9216)
        self.assertLess(abs(observed - expected), 5 * se)

    def test_reproducibility(self):
        self.assertEqual(simulate(200, 0.25, 123), simulate(200, 0.25, 123))

    def test_invalid_inputs(self):
        for shots, p in [(0, 0.0), (10, -0.1), (10, 1.1)]:
            with self.assertRaises(ValueError):
                simulate(shots, p, 1)
        with self.assertRaises(ValueError):
            statevector_bytes(-1)

    def test_memory_formula(self):
        self.assertEqual(statevector_bytes(25), 2**29)
        self.assertEqual(statevector_bytes(30), 16 * 2**30)
        self.assertEqual(statevector_bytes(35), 512 * 2**30)
        self.assertEqual(statevector_bytes(30, "complex64"), 8 * 2**30)


if __name__ == "__main__":
    unittest.main()

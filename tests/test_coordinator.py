import unittest
from agent_framework import Evidence, combine


class TestCoordinator(unittest.TestCase):
    def test_invalid_clock_rejected(self):
        result = combine([Evidence("a", float("nan"), 1, 1)], 1, 1)
        self.assertEqual(dict(result.rejected), {"a": "invalid_clock"})

    def test_conflict_abstains(self):
        result = combine([Evidence("a", 3, 1, 0.5), Evidence("b", 3, -1, 0.5)], 3, 2)
        self.assertEqual(result.action, "abstain")
        self.assertEqual(result.score, 0)

    def test_future_and_stale_are_not_used(self):
        result = combine([Evidence("a", 2, 1, 1), Evidence("b", 11, 1, 1),
                          Evidence("c", 10, -1, 1)], 10, 2)
        self.assertEqual(result.action, "abstain")
        self.assertEqual(dict(result.rejected), {"a": "stale", "b": "future"})

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            combine([Evidence("a", 1, 1, 1), Evidence("a", 1, 1, 1)], 1, 1)

    def test_nonfinite_rejected(self):
        result = combine([Evidence("a", 1, float("nan"), 1)], 1, 1)
        self.assertEqual(dict(result.rejected), {"a": "nonfinite"})

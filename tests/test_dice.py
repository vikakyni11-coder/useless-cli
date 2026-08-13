import unittest

from useless import dice


class DiceTest(unittest.TestCase):
    def test_roll_count(self):
        self.assertEqual(len(dice.roll(3, 6, seed=1)), 3)

    def test_roll_range(self):
        self.assertTrue(all(1 <= side <= 6 for side in dice.roll(10, 6)))

    def test_deterministic_with_seed(self):
        self.assertEqual(dice.roll(2, 6, seed=5), dice.roll(2, 6, seed=5))

    def test_total_matches_sum(self):
        self.assertEqual(dice.total(2, 6, seed=1), sum(dice.roll(2, 6, seed=1)))

    def test_d20_in_range(self):
        self.assertTrue(1 <= dice.roll_d20(seed=1) <= 20)


if __name__ == "__main__":
    unittest.main()

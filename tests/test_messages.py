import unittest

from useless import messages


class MessagesTest(unittest.TestCase):
    def test_greeting_in_pool(self):
        for _ in range(20):
            self.assertIn(messages.greeting(), messages.GREETINGS)

    def test_farewell_in_pool(self):
        for _ in range(20):
            self.assertIn(messages.farewell(), messages.FAREWELLS)

    def test_deterministic_with_seed(self):
        self.assertEqual(messages.greeting(seed=7), messages.greeting(seed=7))

    def test_box_structure(self):
        lines = messages.box("ab").splitlines()
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[0].startswith("##"))
        self.assertIn("ab", lines[1])


if __name__ == "__main__":
    unittest.main()

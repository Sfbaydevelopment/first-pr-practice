import unittest

from hello import greet


class GreetTest(unittest.TestCase):
    def test_default_greeting(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_named_greeting(self):
        self.assertEqual(greet("Dereck"), "Hello, Dereck!")


if __name__ == "__main__":
    unittest.main()

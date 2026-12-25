import unittest

from greeting import greeting


class Tests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greeting('Ann'), 'Hello Ann!')

    def test_greeting_capitalizes_lowercase_name(self):
        self.assertEqual(greeting('ann'), 'Hello Ann!')

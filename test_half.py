import unittest

from negate import half


class Tests(unittest.TestCase):
    def test_half(self):
        self.assertEqual(half(5), 2)

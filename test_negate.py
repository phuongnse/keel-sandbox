import unittest

from negate import negate


class Tests(unittest.TestCase):
    def test_negate(self):
        self.assertEqual(negate(2), -2)

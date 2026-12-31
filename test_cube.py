import unittest

from cube import third_power


class Tests(unittest.TestCase):
    def test_third_power(self):
        self.assertEqual(third_power(2), 8)

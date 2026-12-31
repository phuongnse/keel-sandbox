import unittest

from average import average


class Tests(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([1, 2]), 1.5)

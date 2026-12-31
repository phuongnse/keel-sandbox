import unittest

from cube import cube


class Tests(unittest.TestCase):
    def test_cube(self):
        self.assertEqual(cube(2), 8)

import unittest

from subtract import subtract


class Tests(unittest.TestCase):
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_subtract_negative_result(self):
        self.assertEqual(subtract(3, 5), -2)

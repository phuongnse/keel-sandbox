import unittest

from subtract import subtract


class Tests(unittest.TestCase):
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)

import unittest

from notebook import delete_note


class Tests(unittest.TestCase):
    def test_delete_note(self):
        self.assertEqual(delete_note('bob', 'bob', 1), None)

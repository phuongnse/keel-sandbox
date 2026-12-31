import unittest
from unittest.mock import patch

from notebook import NOTES, delete_note, read_note


class Tests(unittest.TestCase):
    def setUp(self):
        # delete_note changes NOTES, so each test works on its own copy.
        patcher = patch.dict(NOTES)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_owner_deletes_note(self):
        self.assertEqual(delete_note('bob', 'bob', 1), None)
        with self.assertRaises(KeyError):
            read_note('bob', 'bob', 1)

    def test_other_user_cannot_delete_note(self):
        with self.assertRaises(PermissionError):
            delete_note('mallory', 'bob', 1)
        self.assertEqual(read_note('bob', 'bob', 1), 'Call mum')

    def test_missing_note_raises_clear_error(self):
        with self.assertRaises(KeyError) as cm:
            delete_note('bob', 'bob', 99)
        self.assertIn('bob has no note 99', str(cm.exception))

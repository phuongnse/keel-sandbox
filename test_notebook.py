import unittest
from unittest.mock import patch

import notebook
from notebook import delete_note


class Tests(unittest.TestCase):
    def setUp(self):
        # NOTES is shared module state: give each test its own copy and restore it after.
        patcher = patch.dict(notebook.NOTES)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_owner_deletes_own_note(self):
        self.assertIsNone(delete_note('bob', 'bob', 1))
        self.assertNotIn(('bob', 1), notebook.NOTES)
        self.assertIn(('ann', 1), notebook.NOTES)

    def test_other_user_cannot_delete_note(self):
        with self.assertRaises(PermissionError):
            delete_note('eve', 'bob', 1)
        self.assertEqual(notebook.NOTES[('bob', 1)], 'Call mum')

    def test_missing_note_raises_key_error(self):
        with self.assertRaises(KeyError):
            delete_note('bob', 'bob', 99)


if __name__ == '__main__':
    unittest.main()

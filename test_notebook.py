import unittest
from unittest.mock import patch

import notebook
from notebook import delete_note, read_note


class Tests(unittest.TestCase):
    def setUp(self):
        # delete_note changes the shared NOTES dict; restore it after each test.
        patcher = patch.dict(notebook.NOTES)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_owner_deletes_own_note(self):
        self.assertEqual(delete_note('bob', 'bob', 1), None)
        with self.assertRaises(KeyError):
            read_note('bob', 'bob', 1)
        self.assertEqual(read_note('ann', 'ann', 1), 'Buy milk')

    def test_other_user_cannot_delete_note(self):
        with self.assertRaises(PermissionError):
            delete_note('mallory', 'bob', 1)
        self.assertEqual(read_note('bob', 'bob', 1), 'Call mum')

import unittest

from calc import add


class CalcTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_refuses_non_int(self):
        with self.assertRaises(TypeError):
            add("1", "2")
        with self.assertRaises(TypeError):
            add(1, "2")
        with self.assertRaises(TypeError):
            add("1", 2)


if __name__ == "__main__":
    unittest.main()

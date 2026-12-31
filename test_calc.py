import unittest

from calc import add


class CalcTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_rejects_non_int(self):
        for a, b in [("1", "2"), (1, "2"), ("1", 2), (1, 2.5)]:
            with self.subTest(a=a, b=b):
                with self.assertRaises(TypeError):
                    add(a, b)


if __name__ == "__main__":
    unittest.main()

import unittest
from tinyconf import parse

class ParseTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(parse("A=1\n# c\nB = \"x\"\n"), {"A": "1", "B": "x"})

    def test_bad(self):
        with self.assertRaises(ValueError):
            parse("nope")

import unittest
from tinyconf import parse

class ParseTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(parse("A=1\n# c\nB = \"x\"\n"), {"A": "1", "B": "x"})

    def test_export_prefix(self):
        self.assertEqual(parse("export A=1\n"), {"A": "1"})

    def test_bad(self):
        with self.assertRaises(ValueError):
            parse("nope")

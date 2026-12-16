import unittest
from Utilities.result_validation import parse_count, normalize_display

class ResultValidationTests(unittest.TestCase):
    def test_counts(self):
        for text, expected in [(" 12 ",12),("1,234",1234),("0",0)]:
            self.assertEqual(parse_count(text), expected)
    def test_invalid_counts(self):
        for text in ["", "-1", "1,2", "unknown"]:
            with self.assertRaises(ValueError):
                parse_count(text)
    def test_normalize_address(self):
        self.assertEqual(normalize_display("129 Hudson Street\n  New York"), "129 Hudson Street New York")

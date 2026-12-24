import unittest

from textstats import TextStats, analyze


class AnalyzeTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(analyze(""), TextStats(lines=0, words=0, characters=0))

    def test_multiline_text(self):
        self.assertEqual(
            analyze("Hello world\nThis is Python.\n"),
            TextStats(lines=2, words=5, characters=28),
        )

    def test_whitespace_is_not_counted_as_words(self):
        self.assertEqual(analyze("  one\t two  "), TextStats(lines=1, words=2, characters=12))


if __name__ == "__main__":
    unittest.main()

import unittest

from textstats import TextStats, analyze


class CoreEdgeCaseTests(unittest.TestCase):
    def test_whitespace_only_text_has_no_words(self):
        self.assertEqual(analyze(" \t\n\n"), TextStats(lines=2, words=0, characters=4))

    def test_punctuation_stays_part_of_a_word(self):
        self.assertEqual(analyze("hello, world!"), TextStats(lines=1, words=2, characters=13))

    def test_unicode_characters_are_counted(self):
        self.assertEqual(analyze("naïve café"), TextStats(lines=1, words=2, characters=10))

    def test_multiple_line_endings(self):
        self.assertEqual(analyze("a\r\nb\rc"), TextStats(lines=3, words=3, characters=6))


if __name__ == "__main__":
    unittest.main()

import unittest

from slugger import slugify


class SlugifyTests(unittest.TestCase):
    def test_normalizes_a_title(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_collapses_separators(self):
        self.assertEqual(slugify("  many   spaces / here  "), "many-spaces-here")

    def test_removes_accents(self):
        self.assertEqual(slugify("Crème brûlée"), "creme-brulee")

    def test_empty_input_returns_empty_slug(self):
        self.assertEqual(slugify("---"), "")


if __name__ == "__main__":
    unittest.main()

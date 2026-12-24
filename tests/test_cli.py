import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from textstats.cli import main


class CliTests(unittest.TestCase):
    def run_cli(self, *args, stdin=""):
        output = io.StringIO()
        errors = io.StringIO()
        with patch("sys.argv", ["textstats", *args]), patch("sys.stdin", io.StringIO(stdin)), redirect_stdout(output), redirect_stderr(errors):
            code = main()
        return code, output.getvalue(), errors.getvalue()

    def test_reads_standard_input(self):
        code, output, error = self.run_cli(stdin="one two\nthree\n")
        self.assertEqual(code, 0)
        self.assertEqual(output, "lines: 2\nwords: 3\ncharacters: 14\n")
        self.assertEqual(error, "")

    def test_supports_json_output(self):
        code, output, error = self.run_cli("--json", stdin="one two\n")
        self.assertEqual(code, 0)
        self.assertEqual(output, '{"characters": 8, "lines": 1, "words": 2}\n')
        self.assertEqual(error, "")

    def test_reads_a_utf8_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "note.txt"
            path.write_text("café\n", encoding="utf-8")
            code, output, error = self.run_cli(str(path))
        self.assertEqual(code, 0)
        self.assertEqual(output, "lines: 1\nwords: 1\ncharacters: 5\n")
        self.assertEqual(error, "")

    def test_reports_missing_file(self):
        code, output, error = self.run_cli("does-not-exist.txt")
        self.assertEqual(code, 1)
        self.assertEqual(output, "")
        self.assertIn("textstats:", error)


if __name__ == "__main__":
    unittest.main()

import io
import unittest

from csvpeek import CsvSummary, summarize_csv


class SummarizeCsvTests(unittest.TestCase):
    def test_counts_rows_and_preserves_column_order(self):
        data = "name,score\nAda,10\nGrace,9\n"
        self.assertEqual(
            summarize_csv(io.StringIO(data)),
            CsvSummary(columns=("name", "score"), rows=2),
        )

    def test_handles_quoted_commas(self):
        data = "name,note\nAda,\"likes, commas\"\n"
        self.assertEqual(summarize_csv(io.StringIO(data)).rows, 1)

    def test_empty_input_has_no_columns_or_rows(self):
        self.assertEqual(summarize_csv(io.StringIO("")), CsvSummary(columns=(), rows=0))

    def test_header_only_has_zero_rows(self):
        self.assertEqual(summarize_csv(io.StringIO("name,score\n")), CsvSummary(columns=("name", "score"), rows=0))


if __name__ == "__main__":
    unittest.main()

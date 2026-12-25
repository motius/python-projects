import io
import unittest

from jlstats import JsonlSummary, summarize_jsonl


class SummarizeJsonlTests(unittest.TestCase):
    def test_counts_records_and_collects_sorted_keys(self):
        lines = ['{"name": "Ada", "score": 10}\n', '{"name": "Grace", "active": true}\n']
        self.assertEqual(
            summarize_jsonl(lines),
            JsonlSummary(records=2, keys=("active", "name", "score")),
        )

    def test_ignores_blank_lines(self):
        self.assertEqual(summarize_jsonl(io.StringIO("\n{}\n  \n")), JsonlSummary(records=1, keys=()))

    def test_rejects_non_object_json(self):
        with self.assertRaisesRegex(ValueError, "line 1 is not a JSON object"):
            summarize_jsonl(["[]\n"])

    def test_reports_malformed_json_line(self):
        with self.assertRaisesRegex(ValueError, "invalid JSON on line 2"):
            summarize_jsonl(["{}\n", "not-json\n"])


if __name__ == "__main__":
    unittest.main()

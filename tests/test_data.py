import csv
import tempfile
import unittest
from pathlib import Path

from rsbp.data import audit_sentences


class AuditTests(unittest.TestCase):
    def audit(self, rows, headers=None):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sentences.csv"
            with path.open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(headers or ["sent_id", "posting_id_inferred", "text", "flag"])
                writer.writerows(rows)
            before = path.read_bytes()
            result = audit_sentences(path)
            self.assertEqual(path.read_bytes(), before)
            return result

    def test_audit_preserves_text_and_counts_multi_flags_once_per_row(self):
        result = self.audit([
            ["S1", "P1", "Gunakan C++, C#, .NET dan Node.js", ""],
            ["S2", "P1", "Membangun API", "short;near_duplicate"],
            ["S3", "P2", "Membangun API", "short"],
        ])
        self.assertEqual(result["rows"], 3)
        self.assertEqual(result["inferred_posting_groups"], 2)
        self.assertEqual(result["duplicate_text_rows"], 1)
        self.assertEqual(result["flagged_rows"], 2)
        self.assertEqual(result["flag_counts"], {"near_duplicate": 1, "short": 2})
        self.assertEqual(result["sentences_under_six_whitespace_tokens"], 2)

    def test_rejects_duplicate_ids_and_blank_required_fields(self):
        cases = [
            [["S1", "P1", "Python", ""], ["S1", "P2", "SQL", ""]],
            [["S1", "P1", " ", ""]],
            [["S1", "", "Python", ""]],
            [[" S1", "P1", "Python", ""]],
        ]
        for rows in cases:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.audit(rows)

    def test_rejects_wrong_columns_wrong_field_counts_and_empty_corpus(self):
        with self.assertRaises(ValueError):
            self.audit([["Python"]], headers=["Keahlian"])
        for rows in [[], [["S1", "P1", "Python"]], [["S1", "P1", "Python", "", "extra"]]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.audit(rows)

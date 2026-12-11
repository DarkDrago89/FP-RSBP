"""Tes bagian Agil: split evaluasi dan skor precision/recall/F1."""
import csv
import tempfile
import unittest
from pathlib import Path

from types import SimpleNamespace

import json

from rsbp.evaluate import (agreement, bab_tables, bootstrap_f1, make_split, prepare_adjudication,
                           run_scoring, score, validate_annotation)

FIELDS = ["entry_id", "doc_id", "source", "corpus", "unit", "title", "raw_start", "raw_end",
          "text", "text_clean", "flag", "in_scope"]


def write_entries(path: Path, groups: int = 30, per_group: int = 3) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        for corpus in ("primer", "tambahan"):
            for g in range(groups):
                for i in range(per_group):
                    writer.writerow({"entry_id": f"{corpus}-{g}-{i}", "doc_id": f"{corpus}-G{g}",
                                     "source": corpus, "corpus": corpus, "unit": "sentence", "title": "",
                                     "raw_start": 0, "raw_end": 4, "text": "Java", "text_clean": "Java",
                                     "flag": "", "in_scope": 1})


class SplitTests(unittest.TestCase):
    def test_split_is_grouped_seeded_and_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_entries(root / "entries.csv")
            first = make_split(root / "entries.csv", root / "ann", total=20, dev=12)
            self.assertEqual(first["split"], {"dev": 12, "test": 8})
            self.assertEqual(first["distinct_groups"], 20)
            with (root / "ann" / "split.csv").open(encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
            groups = {}
            for row in rows:
                groups.setdefault(row["doc_id"], set()).add(row["split"])
            self.assertTrue(all(len(s) == 1 for s in groups.values()))
            with self.assertRaises(ValueError):
                make_split(root / "entries.csv", root / "ann", total=20, dev=12)
            again = make_split(root / "entries.csv", root / "ann", total=20, dev=12, force=True)
            self.assertEqual(first, again)


class ScoreTests(unittest.TestCase):
    def test_micro_precision_recall_f1(self):
        gold = {"E1": {"split": "test", "technology": {"Java"}, "skill": {"Debugging"}, "role": set()},
                "E2": {"split": "test", "technology": {"JavaScript", "React"}, "skill": set(), "role": set()}}
        predicted = {"E1": {"technology": {"Java", "JavaScript"}, "skill": set(), "role": set()},
                     "E2": {"technology": {"JavaScript"}, "skill": set(), "role": set()}}
        result, errors = score(gold, predicted, "test")
        self.assertEqual((result["technology"]["tp"], result["technology"]["fp"], result["technology"]["fn"]), (2, 1, 1))
        self.assertAlmostEqual(result["technology"]["precision"], 2 / 3)
        self.assertAlmostEqual(result["micro_entity"]["recall"], 2 / 4)
        self.assertIsNone(result["role"]["precision"])  # tanpa positif: denominator nol -> None
        self.assertEqual(len(errors), 3)

    def test_agreement_lists_disagreements(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = []
            for name, tech in (("a", "Java;SQL"), ("b", "Java")):
                path = Path(directory) / f"{name}.csv"
                with path.open("w", encoding="utf-8", newline="") as stream:
                    writer = csv.writer(stream)
                    writer.writerow(["entry_id", "split", "gold_technology", "gold_skill", "gold_role"])
                    writer.writerow(["E1", "dev", tech, "", "Unknown"])
                paths.append(path)
            result = agreement(*paths)
            self.assertAlmostEqual(result["pairwise_f1"]["technology"], 2 / 3)
            self.assertEqual(len(result["disagreements"]), 1)


class AnnotationToolTests(unittest.TestCase):
    def _write(self, path, rows):
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["entry_id", "split", "source", "title", "text", "gold_technology",
                             "gold_skill", "gold_role", "catatan"])
            writer.writerows(rows)

    def test_validator_flags_typos_missing_rows_and_new_entities(self):
        knowledge = SimpleNamespace(technologies={"Laravel": 1, "MySQL": 1}, skills={"Debugging": 1},
                                    roles={"Backend Developer": 1})
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with (root / "split.csv").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerows([["entry_id", "doc_id", "source", "corpus", "split"],
                                  ["E1", "D1", "s", "primer", "dev"], ["E2", "D2", "s", "primer", "test"]])
            self._write(root / "a.csv", [["E1", "dev", "", "", "", "Lavarel;MySQL", "Debugging", "Unknown",
                                          "BARU: Kotlin Multiplatform"]])
            result = validate_annotation(root / "a.csv", knowledge, root / "split.csv")
            self.assertFalse(result["ok"])
            self.assertEqual(result["missing_entries"], ["E2"])
            self.assertEqual(result["unknown_names"][0]["saran"], "Laravel")
            self.assertEqual(result["new_entities_noted"], ["Kotlin Multiplatform"])

    def test_adjudication_fills_agreement_and_marks_conflicts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._write(root / "a.csv", [["E1", "dev", "", "", "t", "Java", "Debugging", "Unknown", ""],
                                         ["E2", "dev", "", "", "t", "SQL", "", "Unknown", ""]])
            self._write(root / "b.csv", [["E1", "dev", "", "", "t", "Java", "Debugging", "", ""],
                                         ["E2", "dev", "", "", "t", "SQL;Python", "", "Unknown", ""]])
            result = prepare_adjudication(root / "a.csv", root / "b.csv", root / "final.csv")
            self.assertEqual(result["entries_need_discussion"], 1)
            with (root / "final.csv").open(encoding="utf-8") as stream:
                rows = {r["entry_id"]: r for r in csv.DictReader(stream)}
            self.assertEqual((rows["E1"]["gold_technology"], rows["E1"]["gold_role"]), ("Java", "Unknown"))
            self.assertEqual(rows["E2"]["gold_technology"], "")
            self.assertIn("A=SQL | B=Python;SQL", rows["E2"]["catatan"])


class ReportingTests(unittest.TestCase):
    """Skor per korpus (primer saja), interval bootstrap, laporan kesepakatan, dan tabel bab."""

    def _gold_and_predictions(self, root: Path) -> None:
        with (root / "split.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["entry_id", "doc_id", "source", "corpus", "split"])
            for i in range(6):
                writer.writerow([f"E{i}", f"D{i}", "s", "primer" if i < 3 else "tambahan", "test"])
        with (root / "gold.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["entry_id", "split", "gold_technology", "gold_skill", "gold_role"])
            for i in range(6):
                writer.writerow([f"E{i}", "test", "Java", "Debugging", "Unknown"])
        with (root / "pred.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["entry_id", "technologies", "skills", "role"])
            for i in range(6):  # primer benar semua; tambahan melewatkan Debugging
                writer.writerow([f"E{i}", "Java", "Debugging" if i < 3 else "", "Unknown"])

    def test_scores_are_split_by_corpus_with_seeded_bootstrap(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self._gold_and_predictions(root)
            report = run_scoring(root / "gold.csv", root / "pred.csv", root / "out", root / "split.csv",
                                 rounds=200)
            test = report["test"]
            self.assertEqual(test["by_corpus"]["primer"]["micro_entity"]["f1"], 1.0)
            self.assertEqual(test["by_corpus"]["tambahan"]["skill"]["recall"], 0.0)
            ci = test["micro_entity_f1_ci95"]
            self.assertLessEqual(ci["lower"], test["micro_entity"]["f1"])
            self.assertGreaterEqual(ci["upper"], test["micro_entity"]["f1"])
            again = run_scoring(root / "gold.csv", root / "pred.csv", root / "out", root / "split.csv",
                                rounds=200)
            self.assertEqual(again["test"]["micro_entity_f1_ci95"], ci)  # seed tetap -> hasil sama
            with (root / "out" / "errors.csv").open(encoding="utf-8") as stream:
                self.assertEqual({r["corpus"] for r in csv.DictReader(stream)}, {"tambahan"})

    def test_bootstrap_without_positives_returns_none(self):
        gold = {"E1": {"split": "test", "technology": set(), "skill": set(), "role": set()}}
        predicted = {"E1": {"technology": set(), "skill": set(), "role": set()}}
        self.assertIsNone(bootstrap_f1(gold, predicted, ["E1"], rounds=50)["lower"])

    def test_agreement_report_is_written(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, tech in (("a", "Java;SQL"), ("b", "Java")):
                with (root / f"{name}.csv").open("w", encoding="utf-8", newline="") as stream:
                    writer = csv.writer(stream)
                    writer.writerow(["entry_id", "split", "gold_technology", "gold_skill", "gold_role"])
                    writer.writerow(["E1", "dev", tech, "", "Unknown"])
            agreement(root / "a.csv", root / "b.csv", out_dir=root / "rep")
            saved = json.loads((root / "rep" / "agreement.json").read_text(encoding="utf-8"))
            self.assertAlmostEqual(saved["pairwise_f1"]["technology"], 2 / 3)
            with (root / "rep" / "disagreements.csv").open(encoding="utf-8") as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 1)

    def test_bab_tables_use_indonesian_decimals_and_dash_for_missing(self):
        prf = {"precision": 0.875, "recall": 0.5, "f1": None, "tp": 7, "fp": 1, "fn": 7}
        scores = {"test": {"technology": prf, "skill": prf, "micro_entity": prf, "entries": 40,
                           "micro_entity_f1_ci95": {"lower": 0.41, "upper": 0.7},
                           "by_corpus": {"primer": {"technology": prf, "skill": prf, "micro_entity": prf,
                                                    "entries": 20}}}}
        text = bab_tables(scores, {"pairwise_f1": {"technology": 0.9, "skill": 0.75, "role": None}})
        self.assertIn("| Technology | 0,875 | 0,500 | – |", text)
        self.assertIn("0,410–0,700", text)
        self.assertIn("| Sebelum adjudikasi | 0,900 | 0,750 | – |", text)
        self.assertIn("primer (n = 20)", text)

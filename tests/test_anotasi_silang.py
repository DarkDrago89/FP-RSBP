"""Tes skema anotasi silang lima anggota (scripts/anotasi_silang.py)."""
import csv
import importlib.util
import tempfile
import unittest
from collections import Counter
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "anotasi_silang", Path(__file__).resolve().parents[1] / "scripts" / "anotasi_silang.py")
silang = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(silang)

FIELDS = ["entry_id", "split", "source", "title", "text", "gold_technology", "gold_skill", "gold_role", "catatan"]


def write_inputs(root: Path) -> None:
    with (root / "split.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["entry_id", "doc_id", "source", "corpus", "split"])
        for i in range(100):
            corpus = "primer" if i % 2 == 0 else "tambahan"
            split = "dev" if i < 60 else "test"
            writer.writerow([f"E{i:03d}", f"D{i}", "s", corpus, split])
    with (root / "template.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        for i in range(100):
            writer.writerow({"entry_id": f"E{i:03d}", "split": "dev" if i < 60 else "test", "text": f"teks {i}"})


class AnotasiSilangTests(unittest.TestCase):
    def test_bagi_gives_40_entries_each_and_two_different_annotators_per_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_inputs(root)
            summary = silang.bagi(root / "template.csv", root / "split.csv", root / "out")
            self.assertEqual(summary["per_anggota"], {name: 40 for name in silang.ANGGOTA})
            plan = list(csv.DictReader((root / "out" / "pembagian_anotasi.csv").open(encoding="utf-8")))
            self.assertEqual(len(plan), 100)
            self.assertTrue(all(row["anotator_A"] != row["anotator_B"] for row in plan))
            per_block = Counter((row["blok"], row["split"]) for row in plan)
            self.assertTrue(all(per_block[(str(b), "dev")] == 12 and per_block[(str(b), "test")] == 8
                                for b in range(1, 6)))
            again = silang.bagi(root / "template.csv", root / "split.csv", root / "out2")
            self.assertEqual(summary, again)
            self.assertEqual((root / "out" / "pembagian_anotasi.csv").read_text(encoding="utf-8"),
                             (root / "out2" / "pembagian_anotasi.csv").read_text(encoding="utf-8"))

    def test_gabung_rebuilds_a_and_b_files_and_rejects_missing_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_inputs(root)
            silang.bagi(root / "template.csv", root / "split.csv", root / "out")
            for name in silang.ANGGOTA:  # isi label tiruan HANYA untuk menguji penggabungan
                path = root / "out" / f"anotasi_{name}.csv"
                rows = list(csv.DictReader(path.open(encoding="utf-8")))
                for row in rows:
                    row["gold_technology"] = f"{name}-{row['peran_anotasi']}"
                with path.open("w", encoding="utf-8", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                    writer.writeheader()
                    writer.writerows(rows)
            result = silang.gabung(root / "out", root / "A.csv", root / "B.csv")
            self.assertEqual(result["entries"], 100)
            a = {r["entry_id"]: r for r in csv.DictReader((root / "A.csv").open(encoding="utf-8"))}
            b = {r["entry_id"]: r for r in csv.DictReader((root / "B.csv").open(encoding="utf-8"))}
            self.assertEqual(list(next(iter(a.values()))), FIELDS)
            self.assertTrue(all(a[e]["gold_technology"].endswith("-A") for e in a))
            self.assertTrue(all(b[e]["gold_technology"].endswith("-B") for e in b))
            self.assertTrue(all(a[e]["gold_technology"] != b[e]["gold_technology"] for e in a))
            lost = root / "out" / f"anotasi_{silang.ANGGOTA[0]}.csv"
            rows = list(csv.DictReader(lost.open(encoding="utf-8")))[:-1]
            with lost.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            with self.assertRaises(ValueError):
                silang.gabung(root / "out", root / "A.csv", root / "B.csv")


if __name__ == "__main__":
    unittest.main()

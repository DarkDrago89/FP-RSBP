"""Tes pembangun lembar kewajaran (scripts/buat_lembar_kewajaran.py)."""
import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "buat_lembar_kewajaran", Path(__file__).resolve().parents[1] / "scripts" / "buat_lembar_kewajaran.py")
lembar = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lembar)


def write(path: Path, header: list[str], rows: list[list]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


class LembarKewajaranTests(unittest.TestCase):
    def test_build_takes_pagerank_and_skips_tiny_communities(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            write(root / "top10_gabungan.csv", ["metric", "rank", "label", "name", "value", "frequency"],
                  [["degree", 1, "Skill", "Komunikasi", 9, 685],
                   ["pagerank", 2, "Skill", "Komunikasi", 0.02, 685],
                   ["pagerank", 1, "Technology", "SQL", 0.03, 530]])
            write(root / "communities_gabungan.csv",
                  ["community", "size", "technologies", "skills", "internal_weight", "dominant_domains", "top_members"],
                  [[0, 40, 30, 10, 99.0, "Backend (9)", "; ".join(f"T{i}" for i in range(20))],
                   [1, 1, 1, 0, 0.0, "Backend (1)", "JWT"]])
            rows, info = lembar.build(root)
        self.assertEqual([r["item"] for r in rows],
                         ["#1 PageRank: SQL", "#2 PageRank: Komunikasi", "Komunitas 0 (40 simpul)"])
        self.assertEqual([r["no"] for r in rows], [1, 2, 3])
        self.assertTrue(rows[2]["keterangan"].endswith(f"T{lembar.TOP_MEMBERS - 1}"))   # dipotong ke TOP_MEMBERS
        self.assertEqual(info["komunitas_dilewati"], ["1 (1 simpul)"])
        for row in rows:   # kolom penilaian tidak pernah diisi skrip
            self.assertEqual((row["wajar (y/t/ragu)"], row["skor 1-5"], row["komentar"]), ("", "", ""))


if __name__ == "__main__":
    unittest.main()

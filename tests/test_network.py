"""Tes bagian Maulana: proyeksi Skill/Technology, centrality dan Louvain."""
import csv
import tempfile
import unittest
from pathlib import Path

from rsbp.network import build_projection, compute_metrics, top_n

FIELDS = ["evidence_id", "entry_id", "doc_id", "source", "corpus", "flag", "unit", "label", "name",
          "matched_alias", "span_start", "span_end", "raw_start", "raw_end", "method", "rule_version"]
ROWS = [  # (entry, corpus, flag, label, name)
    ("E1", "primer", "", "Technology", "Python"), ("E1", "primer", "", "Technology", "SQL"),
    ("E1", "primer", "", "Technology", "Python"),  # sebutan ganda pada entri sama
    ("E2", "tambahan", "", "Technology", "Python"), ("E2", "tambahan", "", "Technology", "SQL"),
    ("E2", "tambahan", "", "Skill", "Analisis Data"),
    ("E3", "primer", "short", "Technology", "Laravel"), ("E3", "primer", "short", "Technology", "PHP"),
    ("E4", "tambahan", "", "JobRole", "Data Analyst"), ("E4", "tambahan", "", "Technology", "Excel"),
]


class NetworkTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.path = Path(self.directory.name) / "evidence.csv"
        with self.path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            for i, (entry, corpus, flag, label, name) in enumerate(ROWS):
                writer.writerow({"evidence_id": i, "entry_id": entry, "corpus": corpus, "flag": flag,
                                 "label": label, "name": name})

    def tearDown(self):
        self.directory.cleanup()

    def test_projection_counts_pairs_once_per_entry_without_roles(self):
        graph = build_projection(self.path)
        self.assertEqual(graph[("Technology", "Python")][("Technology", "SQL")]["weight"], 2)
        self.assertNotIn(("JobRole", "Data Analyst"), graph)
        self.assertIn(("Technology", "Excel"), graph)  # isolate tetap dicatat
        self.assertEqual(graph.number_of_edges(), 4)

    def test_filters_for_sensitivity(self):
        self.assertEqual(build_projection(self.path, corpus="primer").number_of_edges(), 2)
        self.assertNotIn(("Technology", "Laravel"), build_projection(self.path, exclude_flagged=True))

    def test_metrics_and_seeded_louvain(self):
        graph = build_projection(self.path)
        metrics, communities = compute_metrics(graph)
        python = metrics[("Technology", "Python")]
        self.assertEqual(python["degree"], 2)       # jumlah tetangga
        self.assertEqual(python["strength"], 3)     # jumlah bobot
        self.assertAlmostEqual(sum(m["pagerank"] for m in metrics.values()), 1.0)
        self.assertEqual(compute_metrics(graph)[1], communities)
        self.assertEqual(top_n(metrics, "degree", 1)[0]["name"], "Analisis Data")  # seri -> urut nama

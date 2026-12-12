"""Tes bagian Hisyam: import Neo4j aman/idempoten dan aturan inferensi."""
import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from rsbp.graphdb import SCHEMA, check_graph_csv, edge_query, import_graph, node_query, schema_statements
from rsbp.inference import (KEY_COLUMN, OfflineGraph, core_skill_threshold, evaluate_tests, lift,
                            load_queries, npmi, TOP_TRIGGERS)

NODE_FIELDS = ["label", "name", "level", "frequency", "frequency_primary", "entries", "origin"]
EDGE_FIELDS = ["type", "start_label", "start_name", "end_label", "end_name", "frequency",
               "frequency_primary", "explicit_frequency", "origin", "rule"]
NODES = [
    ("Domain", "Software Development", 1, 0), ("Domain", "Backend", 2, 0), ("Domain", "Backend Framework", 3, 0),
    ("Domain", "Frontend", 2, 0), ("Technology", "Laravel", "", 8), ("Technology", "React", "", 5),
    ("Technology", "MySQL", "", 6), ("Skill", "Perancangan API", "", 9), ("Skill", "Debugging", "", 2),
    ("JobRole", "Backend Developer", "", 10),
]
EDGES = [
    ("ISA", "Domain", "Backend", "Domain", "Software Development", 1),
    ("ISA", "Domain", "Backend Framework", "Domain", "Backend", 1),
    ("ISA", "Domain", "Frontend", "Domain", "Software Development", 1),
    ("ISA", "Technology", "Laravel", "Domain", "Backend Framework", 1),
    ("ISA", "Technology", "React", "Domain", "Frontend", 1),
    ("ISA", "Technology", "MySQL", "Domain", "Backend", 1),
    ("PART_OF", "Skill", "Perancangan API", "Domain", "Backend", 1),
    ("PART_OF", "Skill", "Debugging", "Domain", "Software Development", 1),
    ("REQUIRES_DOMAIN", "JobRole", "Backend Developer", "Domain", "Backend", 1),
    ("REQUIRES_SKILL", "JobRole", "Backend Developer", "Skill", "Perancangan API", 7),
    ("REQUIRES_SKILL", "JobRole", "Backend Developer", "Skill", "Debugging", 1),
    ("USES_TECH", "JobRole", "Backend Developer", "Technology", "Laravel", 6),
    ("CO_OCCURS_WITH", "Skill", "Perancangan API", "Technology", "MySQL", 4),
    ("CO_OCCURS_WITH", "Technology", "Laravel", "Technology", "React", 3),
]


def write_graph(root: Path, nodes=NODES, edges=EDGES):
    with (root / "nodes.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=NODE_FIELDS)
        writer.writeheader()
        for label, name, level, freq in nodes:
            writer.writerow({"label": label, "name": name, "level": level, "frequency": freq,
                             "frequency_primary": 0, "entries": freq, "origin": "uji"})
    with (root / "edges.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=EDGE_FIELDS)
        writer.writeheader()
        for kind, sl, sn, el, en, freq in edges:
            writer.writerow({"type": kind, "start_label": sl, "start_name": sn, "end_label": el,
                             "end_name": en, "frequency": freq, "frequency_primary": "",
                             "explicit_frequency": "", "origin": "uji", "rule": "uji"})
    return root / "nodes.csv", root / "edges.csv"


class GraphDbTests(unittest.TestCase):
    def test_queries_use_whitelisted_schema_only(self):
        self.assertIn("MERGE (n:Skill {name: row.name})", node_query("Skill"))
        self.assertIn("r.weight = row.frequency", edge_query("CO_OCCURS_WITH", "Skill", "Technology"))
        self.assertNotIn("weight", edge_query("REQUIRES_SKILL", "JobRole", "Skill"))
        for bad in (lambda: node_query("Skill) DETACH DELETE (x"), lambda: edge_query("ISA", "Skill", "Domain")):
            with self.assertRaises(ValueError):
                bad()

    def test_schema_file_has_four_constraints(self):
        self.assertEqual(len(schema_statements()), 4)

    def test_csv_precheck_counts_anomalies(self):
        nodes = [{"label": "Skill", "name": "A"}, {"label": "Skill", "name": "A"}, {"label": "Chef", "name": "B"}]
        edges = [{"type": "ISA", "start_label": "Skill", "start_name": "A", "end_label": "Domain", "end_name": "X"},
                 {"type": "CO_OCCURS_WITH", "start_label": "Skill", "start_name": "A", "end_label": "Skill", "end_name": "A"}]
        anomalies = check_graph_csv(nodes, edges)["anomalies"]
        self.assertEqual(anomalies["node_ganda"], 1)
        self.assertEqual(anomalies["label_di_luar_skema"], 1)
        self.assertEqual(anomalies["relasi_di_luar_skema"], 1)
        self.assertEqual(anomalies["co_occurs_self_loop"], 1)

    def test_import_sends_data_only_as_parameters_and_is_repeatable(self):
        with tempfile.TemporaryDirectory() as directory:
            nodes_path, edges_path = write_graph(Path(directory))
            driver = MagicMock()
            session = driver.session.return_value.__enter__.return_value
            session.run.return_value.single.return_value = {"n": 0, "w": 7, "f": 8}
            with patch("rsbp.graphdb.graph_stats", return_value={"nodes": {}, "edges": {}}):
                first = import_graph(driver, nodes_path, edges_path)
                calls_first = [c.args[0] for c in session.run.call_args_list]
                session.run.reset_mock()
                second = import_graph(driver, nodes_path, edges_path)
                calls_second = [c.args[0] for c in session.run.call_args_list]
            self.assertEqual(first["import_version"], second["import_version"])
            self.assertEqual(calls_first, calls_second)
            for query in calls_first:
                self.assertNotIn("Perancangan API", query)  # nilai data tidak diinterpolasi
            merges = [q for q in calls_first if "MERGE (a)-[r:" in q]
            self.assertEqual({q.split("[r:")[1].split("]")[0] for q in merges}, set(SCHEMA))


class InferenceTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.graph = OfflineGraph(*write_graph(Path(self.directory.name)))

    def tearDown(self):
        self.directory.cleanup()

    def test_cypher_file_defines_all_rules(self):
        self.assertEqual(set(load_queries()), set(KEY_COLUMN))

    def test_domain_inheritance_is_transitive(self):
        rows = self.graph.domain_inheritance("Laravel")
        self.assertEqual([r["domain"] for r in rows], ["Backend Framework", "Backend", "Software Development"])
        self.assertEqual(rows[-1]["jalur"], ["Laravel", "Backend Framework", "Backend", "Software Development"])
        self.assertEqual(self.graph.domain_inheritance("Tidak Ada"), [])

    def test_implicit_technology_separates_candidates_from_evidence(self):
        rows = {r["teknologi"]: r for r in self.graph.implicit_technology("Backend Developer")}
        self.assertEqual(set(rows), {"Laravel", "MySQL"})  # React (Frontend) tidak ikut
        self.assertEqual(rows["Laravel"]["status"], "eksplisit")
        self.assertEqual(rows["MySQL"]["status"], "kandidat")

    def test_core_and_complementary(self):
        core = self.graph.core_skill("Backend Developer", min_frequency=3, min_share=0.5)
        self.assertEqual([r["skill"] for r in core], ["Perancangan API"])
        recs = self.graph.complementary("Backend Developer", min_frequency=3, min_weight=3, limit=10)
        self.assertEqual({r["rekomendasi"] for r in recs}, {"MySQL", "React"})

    def test_complementary_ranks_by_npmi_not_hub_weight(self):
        # Hub: Komunikasi muncul di 100 dari 200 entri dan bersama kedua pemicu (bobot mentah 5+5=10).
        # Redis spesifik: 4 entri, bersama Laravel 3 kali (bobot mentah 3). NPMI membalik urutannya.
        nodes = NODES + [("Skill", "Komunikasi", "", 100), ("Technology", "Redis", "", 4)]
        edges = EDGES + [("CO_OCCURS_WITH", "Skill", "Perancangan API", "Skill", "Komunikasi", 5),
                         ("CO_OCCURS_WITH", "Technology", "Laravel", "Skill", "Komunikasi", 5),
                         ("CO_OCCURS_WITH", "Technology", "Laravel", "Technology", "Redis", 3)]
        with tempfile.TemporaryDirectory() as folder:
            graph = OfflineGraph(*write_graph(Path(folder), nodes, edges), total_entries=200)
            recs = graph.complementary("Backend Developer", min_frequency=3, min_weight=3, limit=10,
                                       total_entries=200)
        order = [r["rekomendasi"] for r in recs]
        self.assertLess(order.index("Redis"), order.index("Komunikasi"))
        redis = next(r for r in recs if r["rekomendasi"] == "Redis")
        self.assertAlmostEqual(redis["skor"], round(npmi(3, 8, 4, 200), 3))   # f_Laravel = 8, f_Redis = 4
        self.assertEqual(redis["karena"], ["Laravel"])

    def test_complementary_does_not_favour_rare_tag_list_entity(self):
        # Efek AJAX: entitas langka (5 entri) yang selalu ikut di daftar tag bersama kedua pemicu
        # menang dengan jumlah lift (6 + 6 > 5 + 5), padahal MongoDB didukung 20 entri per pemicu.
        freq = {"Perancangan API": 100, "Laravel": 100}
        nodes = [(lb, n, lv, freq.get(n, f)) for lb, n, lv, f in NODES]
        nodes += [("Technology", "AJAX", "", 5), ("Technology", "MongoDB", "", 40)]
        edges = EDGES + [("CO_OCCURS_WITH", "Skill", "Perancangan API", "Technology", "AJAX", 3),
                         ("CO_OCCURS_WITH", "Technology", "Laravel", "Technology", "AJAX", 3),
                         ("CO_OCCURS_WITH", "Skill", "Perancangan API", "Technology", "MongoDB", 20),
                         ("CO_OCCURS_WITH", "Technology", "Laravel", "Technology", "MongoDB", 20)]
        self.assertGreater(2 * lift(3, 100, 5, 1000), 2 * lift(20, 100, 40, 1000))
        with tempfile.TemporaryDirectory() as folder:
            graph = OfflineGraph(*write_graph(Path(folder), nodes, edges), total_entries=1000)
            recs = graph.complementary("Backend Developer", min_frequency=3, min_weight=3, limit=10)
        order = [r["rekomendasi"] for r in recs]
        self.assertLess(order.index("MongoDB"), order.index("AJAX"))

    def test_complementary_sums_only_strongest_triggers(self):
        # Tujuh pemicu (frekuensi 100); Go muncul bersama semuanya. Skor = jumlah NPMI lima terkuat,
        # dan kelima pemicu itulah yang menjadi alasan.
        names = [f"Skill {i}" for i in range(7)]
        weights = [9, 8, 7, 6, 5, 4, 3]
        nodes = NODES + [("Skill", n, "", 100) for n in names] + [("Technology", "Go", "", 50)]
        edges = EDGES + [("REQUIRES_SKILL", "JobRole", "Backend Developer", "Skill", n, 5) for n in names]
        edges += [("CO_OCCURS_WITH", "Skill", n, "Technology", "Go", w) for n, w in zip(names, weights)]
        with tempfile.TemporaryDirectory() as folder:
            graph = OfflineGraph(*write_graph(Path(folder), nodes, edges), total_entries=1000)
            recs = graph.complementary("Backend Developer", min_frequency=3, min_weight=3, limit=10)
        go = next(r for r in recs if r["rekomendasi"] == "Go")
        self.assertEqual(go["jumlah_pemicu"], 7)
        self.assertEqual(go["karena"], names[:TOP_TRIGGERS])
        expected = sum(npmi(w, 100, 50, 1000) for w in weights[:TOP_TRIGGERS])
        self.assertAlmostEqual(go["skor"], round(expected, 3))

    def test_npmi_bounds(self):
        self.assertAlmostEqual(npmi(10, 10, 10, 1000), 1.0)          # selalu bersama
        self.assertAlmostEqual(npmi(10, 100, 100, 1000), 0.0)        # independen: lift 1
        self.assertLess(npmi(3, 500, 500, 1000), 0)                  # lebih jarang dari kebetulan
        self.assertEqual(npmi(0, 10, 10, 1000), 0.0)

    def test_default_threshold_has_floor(self):
        self.assertEqual(core_skill_threshold([1, 1, 2], 10)[0], 3)
        self.assertEqual(core_skill_threshold([], 0)[1], 1.0)

    def test_evaluate_tests_counts_pass_fail(self):
        tests = [{"test_id": "1", "rule": "domain_inheritance", "role": "", "technology": "Laravel",
                  "expect": "contains", "value": "Backend"},
                 {"test_id": "2", "rule": "domain_inheritance", "role": "", "technology": "React",
                  "expect": "contains", "value": "Backend"}]
        result = evaluate_tests(self.graph.run, self.graph, tests)
        self.assertEqual((result["passed"], result["total"]), (1, 2))

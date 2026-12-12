"""Tes explanation & justification (rsbp explain) pada graf kecil yang angkanya bisa dihitung manual.

Graf: Backend Developer (10 entri) REQUIRES_DOMAIN Backend; REQUIRES_SKILL Perancangan API (8) dan
Debugging (1); USES_TECH Laravel (5). Laravel ISA Backend Framework ISA Backend; Symfony juga di bawah
Backend Framework tetapi tidak pernah disebut bersama peran. Perancangan API co-occur dengan Docker (4).
Ambang skill inti default untuk frekuensi [8, 1] adalah (8, 0,05).
"""
import csv
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from rsbp.explain import explain

NODES = [("Domain", "Backend", 0), ("Domain", "Backend Framework", 0), ("JobRole", "Backend Developer", 10),
         ("JobRole", "Data Analyst", 3), ("Technology", "Laravel", 6), ("Technology", "Symfony", 0),
         ("Technology", "Docker", 4), ("Skill", "Perancangan API", 8), ("Skill", "Debugging", 1)]
EDGES = [("ISA", "Domain", "Backend Framework", "Domain", "Backend", ""),
         ("ISA", "Technology", "Laravel", "Domain", "Backend Framework", ""),
         ("ISA", "Technology", "Symfony", "Domain", "Backend Framework", ""),
         ("REQUIRES_DOMAIN", "JobRole", "Backend Developer", "Domain", "Backend", ""),
         ("REQUIRES_SKILL", "JobRole", "Backend Developer", "Skill", "Perancangan API", 8),
         ("REQUIRES_SKILL", "JobRole", "Backend Developer", "Skill", "Debugging", 1),
         ("USES_TECH", "JobRole", "Backend Developer", "Technology", "Laravel", 5),
         ("CO_OCCURS_WITH", "Skill", "Perancangan API", "Technology", "Docker", 4)]
ENTRIES = [("E1", "dev", "Backend Developer", "title", "Kami mencari developer Laravel untuk API"),
           ("E2", "test", "Backend Developer", "title", "Wajib Laravel dan Docker"),  # split test: tidak dipakai
           ("E3", "", "Data Analyst", "title", "Laravel dashboard internal"),           # peran lain
           ("E4", "", "Backend Developer", "text_explicit", "Backend developer menguasai Laravel")]


def build(root: Path) -> None:
    def write(name, fields, rows):
        with (root / name).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    write("nodes.csv", ["label", "name", "level", "frequency", "frequency_primary", "entries", "origin"],
          [{"label": l, "name": n, "level": "", "frequency": f, "frequency_primary": 0, "entries": f,
            "origin": "kamus"} for l, n, f in NODES])
    write("edges.csv", ["type", "start_label", "start_name", "end_label", "end_name", "frequency",
                        "frequency_primary", "explicit_frequency", "origin", "rule"],
          [{"type": t, "start_label": a, "start_name": b, "end_label": c, "end_name": d, "frequency": f,
            "frequency_primary": "", "explicit_frequency": "", "origin": "", "rule": ""}
           for t, a, b, c, d, f in EDGES])
    write("entries.csv", ["entry_id", "doc_id", "source", "corpus", "unit", "title", "raw_start", "raw_end",
                          "text", "text_clean", "flag", "in_scope"],
          [{"entry_id": e, "doc_id": e, "source": "glints", "corpus": "tambahan", "unit": "sentence", "title": "",
            "raw_start": 0, "raw_end": len(t), "text": t, "text_clean": t, "flag": "", "in_scope": 1}
           for e, _, _, _, t in ENTRIES])
    write("entry_predictions.csv", ["entry_id", "role", "role_method", "role_evidence"],
          [{"entry_id": e, "role": r, "role_method": m, "role_evidence": t[:20]} for e, _, r, m, t in ENTRIES])
    evidence = []
    for e, _, _, _, text in ENTRIES:
        for name, label in (("Laravel", "Technology"), ("Docker", "Technology")):
            start = text.find(name)
            if start >= 0:
                evidence.append({"entry_id": e, "label": label, "name": name, "matched_alias": name.lower(),
                                 "span_start": start, "span_end": start + len(name)})
    write("evidence.csv", ["entry_id", "label", "name", "matched_alias", "span_start", "span_end"], evidence)
    write("split.csv", ["entry_id", "doc_id", "source", "corpus", "split"],
          [{"entry_id": e, "doc_id": e, "source": "glints", "corpus": "tambahan", "split": s}
           for e, s, _, _, _ in ENTRIES if s])


class ExplainTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        build(self.root)
        self.kw = {"data_dir": self.root, "split_path": self.root / "split.csv", "out_dir": self.root / "out"}

    def tearDown(self):
        self.tmp.cleanup()

    def rules(self, result):
        return {c["aturan"]: c for c in result["kesimpulan"]}

    def test_technology_explained_with_isa_path_status_and_non_test_evidence(self):
        result = explain("Backend Developer", "Laravel", **self.kw)
        rules = self.rules(result)
        self.assertEqual(rules["R1 Pewarisan domain"]["angka"]["jalur"], ["Laravel", "Backend Framework", "Backend"])
        r2 = rules["R2 Teknologi implisit"]
        self.assertTrue(r2["hasil"])
        self.assertEqual(r2["angka"]["status"], "eksplisit")
        self.assertEqual(r2["angka"]["bukti_eksplisit"], 5)
        ids = [b["entry_id"] for b in result["bukti"]]
        self.assertEqual(sorted(ids), ["E1", "E4"])  # E2 split test dan E3 peran lain tidak dipakai
        self.assertIn("[[Laravel]]", result["bukti"][0]["kalimat"])
        self.assertTrue((self.root / "out" / "Backend_Developer__Laravel.md").exists())

    def test_candidate_technology_is_not_presented_as_required(self):
        r2 = self.rules(explain("Backend Developer", "Symfony", **self.kw))["R2 Teknologi implisit"]
        self.assertEqual(r2["angka"]["status"], "kandidat")
        self.assertIn("bukan kebutuhan pasti", r2["alasan"])

    def test_skill_below_threshold_gets_negative_explanation(self):
        r3 = self.rules(explain("Backend Developer", "Debugging", **self.kw))["R3 Skill inti"]
        self.assertFalse(r3["hasil"])
        self.assertEqual((r3["angka"]["frekuensi"], r3["angka"]["ambang_frekuensi"]), (1, 8))

    def test_complementary_lists_its_triggers(self):
        r4 = self.rules(explain("Backend Developer", "Docker", **self.kw))["R4 Skill pelengkap"]
        self.assertTrue(r4["hasil"])
        self.assertEqual(r4["angka"]["karena"], ["Perancangan API"])

    def test_role_summary_includes_assignment_method_and_core_skills(self):
        result = explain("Backend Developer", **self.kw)
        rules = self.rules(result)
        # Hitungan agregat memakai semua entri (sama dengan graf); hanya kalimat split test yang disembunyikan.
        self.assertEqual(rules["R5 Penetapan JobRole"]["angka"]["metode"], {"title": 2, "text_explicit": 1})
        contoh = rules["R5 Penetapan JobRole"]["angka"]["contoh"]
        self.assertNotIn("E2", [c["entry_id"] for c in contoh])
        self.assertEqual([s["skill"] for s in rules["R3 Skill inti"]["angka"]["skill_inti"]], ["Perancangan API"])
        self.assertEqual(rules["R2 Teknologi implisit"]["angka"]["kandidat"], 1)
        self.assertTrue(result["penjelasan"])

    def test_unknown_names_are_rejected_with_suggestion(self):
        with self.assertRaisesRegex(ValueError, "Laravel"):
            explain("Backend Developer", "Lavarel", **self.kw)
        with self.assertRaisesRegex(ValueError, "Backend Developer"):
            explain("Backend Dev", **self.kw)

    def test_cli_text_output_survives_redirect_on_legacy_encoding(self):
        # Di Windows, keluaran yang dialihkan (`> hasil.txt`, pipe) memakai cp1252 dan tidak bisa
        # mencetak ✓/→; CLI harus tetap menulis UTF-8 tanpa bergantung pada PYTHONIOENCODING.
        data = self.root / "data" / "processed"
        data.mkdir(parents=True)
        build(data)
        src = Path(__file__).resolve().parents[1] / "src"
        env = {**os.environ, "PYTHONPATH": str(src), "PYTHONIOENCODING": "cp1252"}
        run = subprocess.run([sys.executable, "-m", "rsbp", "explain", "--role", "Backend Developer",
                              "--entity", "Laravel", "--teks"], cwd=self.root, env=env, capture_output=True)
        self.assertEqual(run.returncode, 0, run.stderr.decode("utf-8", "replace"))
        self.assertIn("R2 Teknologi implisit ✓", run.stdout.decode("utf-8"))
        self.assertIn("Laravel → Backend Framework → Backend", run.stdout.decode("utf-8"))


class ExplanationCypherTests(unittest.TestCase):
    """cypher/50-penjelasan.cypher: nama kueri lengkap dan hanya memakai parameter yang dikenal."""

    def test_named_queries_and_parameters(self):
        import re
        from rsbp.inference import load_queries
        queries = load_queries(Path(__file__).resolve().parents[1] / "cypher" / "50-penjelasan.cypher")
        expected = {"jelaskan_pewarisan", "jelaskan_teknologi_implisit", "jelaskan_skill_inti",
                    "jelaskan_pelengkap", "jelaskan_peran", "graf_penjelasan_teknologi",
                    "graf_penjelasan_skill", "graf_penjelasan_pelengkap"}
        self.assertEqual(set(queries), expected)
        allowed = {"role", "entity", "min_frequency", "min_share", "min_weight", "limit", "total_entries"}
        for name, query in queries.items():
            self.assertTrue(set(re.findall(r"\$(\w+)", query)) <= allowed, name)
            self.assertNotIn("CALL {", query, f"{name}: pakai CALL (var) {{...}} (Neo4j 5)")


if __name__ == "__main__":
    unittest.main()

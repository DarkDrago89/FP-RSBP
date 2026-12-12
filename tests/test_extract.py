"""Tes bagian Pradipta: pencocokan word boundary, JobRole, co-occurrence dan evidence."""
import csv
import tempfile
import unittest
from pathlib import Path

from rsbp.extract import Extractor, extract_corpus, uses_tech_pairs
from rsbp.taxonomy import load_knowledge

KNOWLEDGE = load_knowledge()
EXTRACTOR = Extractor(KNOWLEDGE)


def names(text):
    return {m.name for m in EXTRACTOR.mentions(text)}


class MatchingTests(unittest.TestCase):
    def test_java_not_inside_javascript(self):
        self.assertEqual(names("Menguasai JavaScript"), {"JavaScript"})
        self.assertEqual(names("Java dan JavaScript"), {"Java", "JavaScript"})

    def test_punctuated_technologies_stay_intact(self):
        self.assertEqual(names("Pengalaman Node.js"), {"Node.js"})        # bukan JS -> JavaScript
        self.assertEqual(names("ASP.NET MVC developer") & {".NET"}, {".NET"})
        self.assertEqual(names("C++ atau C#"), {"C++", "C#"})            # bukan C
        self.assertEqual(names("Vue.js dan React Native"), {"Vue.js", "React Native"})

    def test_aliases_and_typos_are_normalised(self):
        self.assertEqual(names("menguasai Lavarel"), {"Laravel"})
        self.assertEqual(names("JS dan Javascript"), {"JavaScript"})
        self.assertEqual(names("PostgreSQL / postgre"), {"PostgreSQL"})

    def test_short_aliases_need_programming_list_context(self):
        self.assertIn("R", names("python, r, or sql"))
        self.assertIn("Go", names("Java, Go, or Python"))
        self.assertNotIn("Go", names("prepare go-live with Python, Java"))
        self.assertNotIn("C", names("Jl. Merdeka Blok C No. 5"))
        self.assertIn("C", names("Familiar with C, C++, Python"))

    def test_ambiguous_word_excel_as_verb_is_rejected(self):
        self.assertNotIn("Microsoft Excel", names("You will excel in a fast-paced team"))
        self.assertIn("Microsoft Excel", names("Mahir Excel dan SQL"))

    def test_bilingual_skills(self):
        self.assertIn("Manajemen Basis Data", names("Pengelolaan database MySQL"))
        self.assertIn("Manajemen Basis Data", names("database management with MySQL"))
        self.assertIn("Kerja Sama Tim", names("mampu bekerja dalam tim"))

    def test_review_v2_false_positives_are_gone(self):
        # Temuan tinjauan evidence 12 Des (entri non-test).
        self.assertNotIn("Pengembangan Perangkat Lunak", names("Python (Programming Language), SQL"))
        self.assertIn("Pengembangan Perangkat Lunak", names("Passion for programming and clean code"))
        found = names("react amazon web service aws javascript")
        self.assertIn("AWS", found)
        self.assertNotIn("Perancangan API", found)
        self.assertIn("Perancangan API", names("integrating with APIs and web services"))
        self.assertNotIn("Analisis Data", names("communicative, collaborative, data-driven"))
        self.assertIn("Sistem CRM", names("integrasi dengan CRM dan dashboard"))
        self.assertNotIn("Sistem ERP", names("integrasi dengan CRM dan dashboard"))
        self.assertNotIn("Optimasi Performa Aplikasi", names("developing scalable AI solutions"))

    def test_review_v2_new_terms(self):
        self.assertEqual(names("aws sagemaker dan vertex ai") & {"Amazon SageMaker", "Vertex AI"},
                         {"Amazon SageMaker", "Vertex AI"})
        self.assertIn("SourceTree", names("Git dan SourceTree untuk manajemen kode"))
        self.assertIn("Keamanan Informasi", names("perangkat lunak (sistem operasi, antivirus)"))
        self.assertIn("SPSS", names("sql, phyton/sas/spps, r"))

    def test_spans_point_to_original_text(self):
        text = "Membangun&nbsp;REST API dengan Laravel"
        for mention in EXTRACTOR.mentions(text):
            self.assertEqual(text[mention.start:mention.end], mention.alias)


class RoleTests(unittest.TestCase):
    def test_title_priority(self):
        self.assertEqual(EXTRACTOR.assign_role("Full Stack Developer (Backend Heavy)", "", [])[0], "Full Stack Developer")
        self.assertEqual(EXTRACTOR.assign_role("IT Programmer Laravel", "", [])[0], "Backend Developer")
        self.assertEqual(EXTRACTOR.assign_role("IT Business Analyst", "", [])[0], "Business Analyst")
        self.assertEqual(EXTRACTOR.assign_role("Programmer", "", [])[0], "Software Engineer")

    def test_review_v2_title_patterns(self):
        role = lambda title: EXTRACTOR.assign_role(title, "", [])[0]
        self.assertEqual(role("Data Analist"), "Data Analyst")
        self.assertEqual(role("Data Architect - Insurance"), "Data Engineer")
        self.assertEqual(role("Solutions Architect"), "IT Consultant")
        self.assertEqual(role("Software Architect"), "Software Engineer")
        self.assertEqual(role("Data Center Officer"), "Network & System Administrator")

    def test_non_role_titles_give_no_role(self):
        # Kasus negatif R5: judul non-peran TI tidak boleh memberi peran lewat pola judul.
        for title in ("Admin Gudang", "Data Protection Officer", "Data Compliance Support", "Sales Executive"):
            role, method, _ = EXTRACTOR.assign_role(title, "", [])
            self.assertEqual((role, method), ("Unknown", "unknown"), title)

    def test_text_requires_explicit_role_noun(self):
        role, method, _ = EXTRACTOR.assign_role("", "Bergabung sebagai Backend Developer", [])
        self.assertEqual((role, method), ("Backend Developer", "text_explicit"))
        text = "Integrasi backend"
        role, method, _ = EXTRACTOR.assign_role("", text, EXTRACTOR.mentions(text))
        self.assertNotEqual(method, "text_explicit")

    def test_dominant_domain_or_unknown(self):
        text = "Menguasai Laravel, MySQL dan PostgreSQL"
        role, method, _ = EXTRACTOR.assign_role("", text, EXTRACTOR.mentions(text))
        self.assertEqual((role, method), ("Database Administrator", "dominant_domain"))
        tie = "Laravel dan React"
        self.assertEqual(EXTRACTOR.assign_role("", tie, EXTRACTOR.mentions(tie))[1], "unknown")
        self.assertEqual(EXTRACTOR.assign_role("", "Jujur dan disiplin", [])[0], "Unknown")

    def test_uses_tech_pattern(self):
        text = "Membangun API menggunakan Laravel"
        self.assertIn(("Perancangan API", "Laravel"), uses_tech_pairs(text, EXTRACTOR.mentions(text)))


class CorpusTests(unittest.TestCase):
    def test_cooccurrence_once_per_entry_and_canonical(self):
        rows = [
            {"entry_id": "E1", "text": "Python, SQL, Python dan SQL"},
            {"entry_id": "E2", "text": "SQL and Python"},
            {"entry_id": "E3", "text": "Laravel"},
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            fields = ["entry_id", "doc_id", "source", "corpus", "unit", "title", "raw_start", "raw_end",
                      "text", "text_clean", "flag", "in_scope"]
            with (root / "entries.csv").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                for row in rows:
                    writer.writerow({**row, "doc_id": row["entry_id"], "source": "mendeley", "corpus": "primer",
                                     "unit": "sentence", "title": "", "raw_start": 0, "raw_end": len(row["text"]),
                                     "text_clean": row["text"], "flag": "", "in_scope": 1})
            extract_corpus(root / "entries.csv", root / "out", root / "rep", KNOWLEDGE, root / "none.csv")
            with (root / "out" / "edges.csv").open(encoding="utf-8") as stream:
                cooc = [e for e in csv.DictReader(stream) if e["type"] == "CO_OCCURS_WITH"]
            self.assertEqual(len(cooc), 1)
            self.assertEqual((cooc[0]["start_name"], cooc[0]["end_name"], cooc[0]["frequency"]),
                             ("Python", "SQL", "2"))
            with (root / "out" / "evidence.csv").open(encoding="utf-8") as stream:
                evidence = [e for e in csv.DictReader(stream) if e["label"] != "JobRole"]
            self.assertEqual(sum(e["entry_id"] == "E1" for e in evidence), 4)  # semua penyebutan tetap tercatat
            # edges.csv harus berurutan tetap: hash CSV dipakai sebagai import_version Neo4j, jadi urutan
            # yang berubah antar-jalan membuat data yang sama dianggap versi baru.
            with (root / "out" / "edges.csv").open(encoding="utf-8") as stream:
                keys = [(e["type"], e["start_label"], e["start_name"], e["end_label"], e["end_name"])
                        for e in csv.DictReader(stream)]
            self.assertEqual(keys, sorted(keys))

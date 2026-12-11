"""Tes bagian Agil: normalisasi teks dan pra-pemrosesan korpus."""
import csv
import tempfile
import unittest
from pathlib import Path

from rsbp.preprocess import (Posting, apply_scope, build_entries, deduplicate, parse_skill_list,
                             preprocess, url_key)
from rsbp.text import clean_display, dedup_key, match_view, split_sentences


class TextTests(unittest.TestCase):
    def test_match_view_keeps_length_and_folds(self):
        raw = "Menguasai&nbsp;Node.JS​ dan C#"
        view = match_view(raw)
        self.assertEqual(len(view), len(raw))
        self.assertIn("node.js", view)
        self.assertIn("c#", view)
        self.assertNotIn("&nbsp;", view)

    def test_clean_display_collapses_spaces_and_entities(self):
        self.assertEqual(clean_display("  Laravel&nbsp;&amp;   MySQL ​"), "Laravel & MySQL")
        self.assertEqual(dedup_key("Build API. "), dedup_key("build   api"))

    def test_split_keeps_technology_punctuation_and_abbreviations(self):
        text = "Experience with Node.js and .NET Core. Know C++, e.g. STL; Strong SQL"
        pieces = [text[s:e] for s, e in split_sentences(text)]
        self.assertEqual(pieces, ["Experience with Node.js and .NET Core.", "Know C++, e.g. STL;", "Strong SQL"])

    def test_split_spans_index_original_text(self):
        text = "• Laravel developer • Vue.js"
        for start, end in split_sentences(text):
            self.assertEqual(text[start:end], text[start:end].strip())
        self.assertEqual([text[s:e] for s, e in split_sentences(text)], ["Laravel developer", "Vue.js"])


class PreprocessTests(unittest.TestCase):
    def test_skill_list_is_parsed_without_eval(self):
        self.assertEqual(parse_skill_list("['SQL', 'C#']"), ["SQL", "C#"])
        for bad in ("__import__('os')", "{'a': 1}", "[1, 2]"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse_skill_list(bad)

    def test_url_key_drops_query_and_fragment(self):
        self.assertEqual(url_key("https://glints.com/id/job/abc?utm=1#x"), url_key("https://glints.com/id/job/abc/"))

    def _posting(self, doc_id, title="Data Analyst", url="", text="python", source="glints"):
        return Posting(doc_id, source, "f.csv", 2, title, "", url, "skill_tags", text)

    def test_duplicates_by_url_and_description_are_marked(self):
        long_text = "x" * 250
        postings = [self._posting("A", url="g/1"), self._posting("B", url="g/1"),
                    self._posting("C", url="g/2", text=long_text), self._posting("D", url="g/3", text=long_text)]
        reasons = deduplicate(postings)
        self.assertEqual([p.duplicate_of for p in postings], ["", "A", "", "C"])
        self.assertEqual(sum(reasons.values()), 2)

    def test_scope_excludes_non_it_titles_but_keeps_it_roles(self):
        postings = [self._posting("A", "Graphic Designer"), self._posting("B", "Sales Data Analyst"),
                    self._posting("C", "Salesforce Developer"), self._posting("D", "Digital Marketing")]
        apply_scope(postings)
        self.assertEqual([p.in_scope for p in postings], [False, True, True, False])

    def test_scope_review_rules(self):
        cases = {
            "Footwear Developer Staff": False,      # pengecualian keras mengalahkan "developer"
            "Mechanical & Electrical Technician Data Center": False,
            "Staff Entry Data": False, "KURIR VERIFIKASI DATA/DOKUMEN": False,
            "Designer": False, "Digital Designer": False, "Staff Finance PT Data": False,
            "Data Warehouse Engineer": True, "Data Warehouse Supervisor": True,
            "Data Analyst (Finance)": True, "UI/UX Designer": True, "Data Entry and Analyst": True,
        }
        postings = [self._posting(str(i), title) for i, title in enumerate(cases)]
        apply_scope(postings)
        self.assertEqual({p.title: p.in_scope for p in postings}, cases)

    def test_entries_are_exact_raw_substrings(self):
        posting = Posting("JST-1", "jobstreet", "f.csv", 2, "Backend Developer", "", "j/1", "sentence",
                          "Build REST API with Laravel. Build REST API with Laravel. Use Git")
        entries = build_entries(posting)
        self.assertEqual(len(entries), 2)  # kalimat identik dalam lowongan yang sama disimpan sekali
        for entry in entries:
            self.assertEqual(posting.raw_text[entry["raw_start"]:entry["raw_end"]], entry["text"])

    def test_preprocess_end_to_end_on_fixture(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            primary = root / "job_sentences.csv"
            with primary.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["sent_id", "posting_id_inferred", "text", "flag"])
                writer.writerow(["S1", "P1", "Menguasai Laravel", "short"])
            glints = root / "glints.csv"
            with glints.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["title", "link", "skills", "Salary", "Work Type", "Work Mode", "Education",
                                 "Location", "Experience", "company"])
                writer.writerow(["Data Analyst", "https://g/j/1?x=1", "['SQL']", "", "", "", "", "", "", "A"])
                writer.writerow(["Data Analyst", "https://g/j/1?x=2", "['SQL']", "", "", "", "", "", "", "A"])
            jobs = root / "jobs.csv"
            with jobs.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["Job Title", "Link", "Company Name", "Location", "Job Type", "Salary",
                                 "Job Description"])
                writer.writerow(["Graphic Designer", "https://j/9", "B", "", "", "", "Use Photoshop."])
            summary = preprocess(root / "out", root / "rep", primary, (glints,), (jobs,), None)
            self.assertEqual(summary["duplicates_dropped"], {"glints:url": 1})
            self.assertEqual(summary["entries_in_scope"], 2)
            self.assertEqual(summary["primary_flagged_entries"], 1)

"""Tes bagian Andie: kamus skill/domain dan validasi taksonomi."""
import shutil
import tempfile
import unittest
from pathlib import Path

from rsbp.taxonomy import DICTIONARY_DIR, check_knowledge, find_cycles, load_knowledge


class TaxonomyTests(unittest.TestCase):
    def test_project_dictionaries_are_valid_and_acyclic(self):
        summary = check_knowledge(load_knowledge())
        self.assertEqual(summary["isa_cycles"], 0)
        self.assertEqual(summary["example_chain"], "Laravel -> Backend Framework -> Backend -> Software Development")
        self.assertGreater(summary["skills"], 50)
        self.assertEqual(summary["names_shared_across_labels"], {})

    def test_find_cycles_reports_loop(self):
        self.assertEqual(find_cycles([("A", "B"), ("B", "C")]), [])
        cycles = find_cycles([("A", "B"), ("B", "C"), ("C", "A")])
        self.assertEqual(len(cycles), 1)
        self.assertEqual(cycles[0][0], cycles[0][-1])

    def test_inheritance_reaches_all_ancestors(self):
        knowledge = load_knowledge()
        self.assertEqual(knowledge.entity_domains("Technology", "Laravel"),
                         {"Backend Framework", "Backend", "Software Development"})
        self.assertIn("Data Analytics", knowledge.entity_domains("Skill", "Analisis Data"))

    def _broken_copy(self, directory: Path, file: str, find: str, replace: str) -> Path:
        target = directory / "dict"
        shutil.copytree(DICTIONARY_DIR, target)
        path = target / file
        text = path.read_text(encoding="utf-8")
        self.assertIn(find, text)
        path.write_text(text.replace(find, replace, 1), encoding="utf-8")
        return target

    def test_detects_cycle_unknown_parent_and_alias_collision(self):
        cases = [
            ("domain.csv", "Software Development,,1,", "Software Development,Backend,1,", "Siklus ISA"),
            ("technology.csv", "Laravel,Backend Framework,", "Laravel,Backend Framwork,", "tidak dikenal"),
            ("skill.csv", "debugging;memperbaiki bug", "debugging;laravel", "Alias 'laravel'"),
        ]
        for file, find, replace, message in cases:
            with self.subTest(file=file), tempfile.TemporaryDirectory() as directory:
                broken = self._broken_copy(Path(directory), file, find, replace)
                with self.assertRaises(ValueError) as error:
                    check_knowledge(load_knowledge(broken))
                self.assertIn(message, str(error.exception))

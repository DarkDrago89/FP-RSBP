"""Tes pemetaan anotasi bahasa natural ke nama baku (scripts/pemetaan_anotasi.py)."""
import csv
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("pemetaan_anotasi", ROOT / "scripts" / "pemetaan_anotasi.py")
pemetaan = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pemetaan)

from rsbp.taxonomy import load_knowledge  # noqa: E402

VOCAB = pemetaan.Vocabulary(load_knowledge(ROOT / "resource" / "dictionaries"))


def _write(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def _read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


class ParseLabelsTest(unittest.TestCase):
    def test_json_and_semicolon_lists_keep_order_without_duplicates(self):
        self.assertEqual(pemetaan.parse_labels('["SQL", "Python", "sql"]'), ["SQL", "Python"])
        self.assertEqual(pemetaan.parse_labels("Laravel; MySQL ;"), ["Laravel", "MySQL"])
        self.assertEqual(pemetaan.parse_labels("[]"), [])


class SuggestTest(unittest.TestCase):
    def test_exact_name_and_alias_are_resolved(self):
        self.assertEqual(VOCAB.suggest("technology", "Python")[::2], ("Python", "nama baku"))
        self.assertEqual(VOCAB.suggest("technology", "React.js")[::2], ("React", "alias di kamus"))

    def test_short_unknown_label_is_not_forced_onto_lookalike(self):
        usulan, _, dasar = VOCAB.suggest("technology", "IPOS")
        self.assertEqual(usulan, "")
        self.assertIn("BARU", dasar)

    def test_indonesian_role_label_maps_to_jobrole(self):
        self.assertEqual(VOCAB.suggest("role", "Pengembang Frontend")[0], "Frontend Developer")
        self.assertEqual(VOCAB.suggest("role", "Spesialis Dukungan TI")[0], "IT Support Specialist")

    def test_free_skill_phrase_gets_candidate_but_no_decision(self):
        usulan, _, dasar = VOCAB.suggest("skill", "Penyusunan dokumentasi teknis")
        self.assertEqual(usulan, "Dokumentasi Teknis")
        self.assertIn("perlu dicek", dasar)


class BuildApplyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.source, self.mapping = root / "sumber.csv", root / "pemetaan.csv"
        self.roles, self.out = root / "peran.csv", root / "final.csv"
        _write(self.source, pemetaan.FIELDS, [
            {"entry_id": "E1", "split": "dev", "source": "s", "title": "Junior Data Engineer", "text": "x",
             "gold_technology": json.dumps(["Python", "Clojure"]),
             "gold_skill": json.dumps(["Penyusunan dokumentasi teknis", "Fotografi produk"]),
             "gold_role": "Data Engineer", "catatan": "templat"},
            {"entry_id": "E2", "split": "test", "source": "s", "title": "", "text": "mengelola server kantor",
             "gold_technology": "[]", "gold_skill": json.dumps(["Penyusunan dokumentasi teknis"]),
             "gold_role": "Administrator Sistem", "catatan": ""},
        ])
        self.summary = pemetaan.build(self.source, self.mapping, self.roles, VOCAB)

    def tearDown(self):
        self.tmp.cleanup()

    def _decide(self, decisions, role_decision):
        rows = _read(self.mapping)
        for row in rows:
            row["keputusan"] = row["keputusan"] or decisions.get(row["label_asli"], "")
        _write(self.mapping, pemetaan.MAPPING_FIELDS, rows)
        roles = _read(self.roles)
        for row in roles:
            row["keputusan"] = role_decision
        _write(self.roles, pemetaan.ROLE_FIELDS, roles)

    def test_build_prefills_only_dictionary_matches(self):
        rows = {r["label_asli"]: r for r in _read(self.mapping)}
        self.assertEqual(rows["Python"]["keputusan"], "Python")
        self.assertEqual(rows["Data Engineer"]["keputusan"], "Data Engineer")
        self.assertEqual(rows["Penyusunan dokumentasi teknis"]["keputusan"], "")
        self.assertEqual(rows["Penyusunan dokumentasi teknis"]["jumlah"], "2")
        self.assertEqual([r["entry_id"] for r in _read(self.roles)], ["E2"])

    def test_apply_refuses_empty_or_invalid_decisions(self):
        result = pemetaan.apply(self.source, self.mapping, self.roles, self.out, VOCAB)
        self.assertFalse(result["ok"])
        self._decide({"Clojure": "BARU", "Penyusunan dokumentasi teknis": "Dokumentasi Teknis",
                      "Fotografi produk": "Fotografi", "Administrator Sistem": "Network & System Administrator"},
                     "Unknown")
        result = pemetaan.apply(self.source, self.mapping, self.roles, self.out, VOCAB)
        self.assertFalse(result["ok"])
        self.assertTrue(any("Fotografi" in p for p in result["problems"]))
        self.assertFalse(self.out.exists())

    def test_apply_writes_semicolon_gold_with_new_entities_in_notes(self):
        self._decide({"Clojure": "BARU", "Penyusunan dokumentasi teknis": "Dokumentasi Teknis",
                      "Fotografi produk": "BUANG", "Administrator Sistem": "Network & System Administrator"},
                     "Unknown")
        result = pemetaan.apply(self.source, self.mapping, self.roles, self.out, VOCAB)
        self.assertTrue(result["ok"], result)
        rows = {r["entry_id"]: r for r in _read(self.out)}
        self.assertEqual(rows["E1"]["gold_technology"], "Python")
        self.assertEqual(rows["E1"]["gold_skill"], "Dokumentasi Teknis")
        self.assertEqual(rows["E1"]["gold_role"], "Data Engineer")
        self.assertEqual(rows["E1"]["catatan"], "BARU: Clojure;templat")
        self.assertEqual(rows["E2"]["gold_role"], "Unknown")
        self.assertEqual(result["skill_dibuang"], 1)

    def test_role_kept_when_members_decide_it_is_explicit(self):
        self._decide({"Clojure": "BARU", "Penyusunan dokumentasi teknis": "Dokumentasi Teknis",
                      "Fotografi produk": "BUANG", "Administrator Sistem": "Network & System Administrator"},
                     "pertahankan")
        pemetaan.apply(self.source, self.mapping, self.roles, self.out, VOCAB)
        rows = {r["entry_id"]: r for r in _read(self.out)}
        self.assertEqual(rows["E2"]["gold_role"], "Network & System Administrator")


class VerificationTest(unittest.TestCase):
    """Usulan yang belum dicek dibagi ke anggota, lalu hasil cek ditulis kembali ke lembar pemetaan."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.mapping, self.dir = base / "pemetaan.csv", base / "verifikasi"
        pending = "diisi Claude, perlu diverifikasi"
        rows = [{"jenis": "technology", "label_asli": "Python", "keputusan": "Python", "catatan_keputusan": ""},
                {"jenis": "technology", "label_asli": "RDBMS", "keputusan": "BUANG",
                 "catatan_keputusan": pending + ": kategori"},
                {"jenis": "role", "label_asli": "Pengembang Java", "keputusan": "Backend Developer",
                 "catatan_keputusan": pending}]
        rows += [{"jenis": "skill", "label_asli": f"label {i}", "keputusan": "Komunikasi",
                  "catatan_keputusan": pending} for i in range(5)]
        _write(self.mapping, pemetaan.MAPPING_FIELDS, [{f: r.get(f, "") for f in pemetaan.MAPPING_FIELDS}
                                                       for r in rows])

    def tearDown(self):
        self.tmp.cleanup()

    def _fill(self, name, values):
        path = self.dir / f"verifikasi_{name}.csv"
        rows = _read(path)
        for row, value in zip(rows, values):
            row["cek"] = value
        _write(path, pemetaan.VERIFY_FIELDS, rows)

    def test_split_skips_already_decided_rows_and_covers_every_pending_one(self):
        result = pemetaan.split_verification(self.mapping, self.dir, doc_path=None)
        self.assertEqual(result["per_anggota"], {"Agil": 2, "Andie": 2, "Pradipta": 2, "Hisyam": 1, "Maulana": 0})
        agil = _read(self.dir / "verifikasi_Agil.csv")
        self.assertEqual([r["label_asli"] for r in agil], ["RDBMS", "Pengembang Java"])
        self.assertEqual(agil[0]["alasan"], "kategori")

    def test_merge_refuses_empty_or_invalid_and_writes_nothing(self):
        pemetaan.split_verification(self.mapping, self.dir, doc_path=None)
        before = self.mapping.read_bytes()
        result = pemetaan.merge_verification(self.mapping, self.dir, VOCAB)
        self.assertFalse(result["ok"])
        for name in ("Agil", "Andie", "Pradipta", "Hisyam"):
            self._fill(name, ["ok", "ok"])
        self._fill("Andie", ["Bukan Nama Baku", "ok"])
        result = pemetaan.merge_verification(self.mapping, self.dir, VOCAB)
        self.assertFalse(result["ok"])
        self.assertTrue(any("Bukan Nama Baku" in p for p in result["problems"]))
        self.assertEqual(self.mapping.read_bytes(), before)

    def test_merge_records_who_verified_and_what_changed(self):
        pemetaan.split_verification(self.mapping, self.dir, doc_path=None)
        self._fill("Agil", ["BARU", "ok"])
        for name in ("Andie", "Pradipta", "Hisyam"):
            self._fill(name, ["ok", "ok"])
        result = pemetaan.merge_verification(self.mapping, self.dir, VOCAB)
        self.assertTrue(result["ok"], result)
        self.assertEqual((result["diverifikasi"], result["diubah"]), (7, 1))
        rows = {r["label_asli"]: r for r in _read(self.mapping)}
        self.assertEqual(rows["RDBMS"]["keputusan"], "BARU")
        self.assertEqual(rows["RDBMS"]["catatan_keputusan"], "diubah Agil (usulan: BUANG)")
        self.assertEqual(rows["Pengembang Java"]["catatan_keputusan"], "diverifikasi Agil")
        self.assertEqual(rows["Python"]["catatan_keputusan"], "")


if __name__ == "__main__":
    unittest.main()

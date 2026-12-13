"""Tes lembar Excel (scripts/lembar_excel.py): isian yang diketik di Excel kembali utuh ke CSV."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("lembar_excel", ROOT / "scripts" / "lembar_excel.py")
excel = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(excel)

from rsbp.taxonomy import load_knowledge  # noqa: E402

KNOWLEDGE = load_knowledge(ROOT / "resource" / "dictionaries")


class ExcelRoundTripTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_verification_sheet_reads_back_what_the_member_typed(self):
        rows = [{"no": "1", "jenis": "skill", "label_asli": "Desain grafis", "jumlah": "2", "contoh_entri": "E1",
                 "usulan": "BARU", "kandidat_lain": "", "alasan": "belum ada di kamus", "cek": "", "catatan": ""},
                {"no": "2", "jenis": "role", "label_asli": "Pengembang Java", "jumlah": "1", "contoh_entri": "E2",
                 "usulan": "Backend Developer", "kandidat_lain": "", "alasan": "", "cek": "", "catatan": ""}]
        path = self.dir / "verifikasi_X.xlsx"
        excel.verification_workbook("X", rows, KNOWLEDGE).save(path)
        wb = load_workbook(path)
        self.assertEqual(wb.sheetnames, ["Petunjuk", "Isian", "Kamus"])
        sheet = wb["Isian"]
        sheet["I2"], sheet["I3"], sheet["J3"] = "ok", "Software Engineer", "judul umum"
        wb.save(path)
        back = excel._sheet_rows(path)
        self.assertEqual([r["cek"] for r in back], ["ok", "Software Engineer"])
        self.assertEqual(back[1]["catatan"], "judul umum")
        self.assertEqual(back[0]["label_asli"], "Desain grafis")

    def test_numbers_typed_in_excel_come_back_as_plain_text(self):
        rows = [{"no": "1", "jenis": "entitas", "item": "#1 PageRank: JavaScript", "keterangan": "",
                 "wajar (y/t/ragu)": "", "skor 1-5": "", "komentar": ""}]
        path = self.dir / "kewajaran.xlsx"
        excel.rating_workbook(rows).save(path)
        wb = load_workbook(path)
        wb["Isian"]["E2"], wb["Isian"]["F2"] = "y", 5.0
        wb.save(path)
        back = excel._sheet_rows(path)[0]
        self.assertEqual((back["wajar (y/t/ragu)"], back["skor 1-5"], back["no"]), ("y", "5", "1"))


class ErrorSheetTest(unittest.TestCase):
    def test_errors_get_their_domain_owner_and_entry_context(self):
        entity, role = excel.error_owner(ROOT / "resource" / "dictionaries")
        errors = [{"split": "dev", "corpus": "tambahan", "entry_id": "E1", "type": "technology", "error": "FN",
                   "name": "ABAP"},
                  {"split": "test", "corpus": "primer", "entry_id": "E2", "type": "role", "error": "FP",
                   "name": "Data Analyst"},
                  {"split": "test", "corpus": "primer", "entry_id": "E2", "type": "skill", "error": "FN",
                   "name": "Perancangan API"}]
        gold = {"E1": {"title": "SAP Developer", "text": "Menguasai ABAP", "gold_technology": "ABAP;SAP"},
                "E2": {"title": "", "text": "Membuat API", "gold_skill": "Perancangan API", "gold_role": "Unknown"}}
        predicted = {"E1": {"technologies": "SAP"}, "E2": {"skills": "", "role": "Data Analyst"}}
        rows = excel.error_rows(errors, gold, predicted, entity, role)
        self.assertEqual([(r["no"], r["pemilik"], r["nama"]) for r in rows],
                         [(1, "Agil", "Data Analyst"), (2, "Andie", "Perancangan API"), (3, "Maulana", "ABAP")])
        self.assertEqual(rows[2]["label_gold"], "ABAP; SAP")  # kategori ganda ABAP -> pemilik kategori pertama
        self.assertEqual(rows[2]["cuplikan_teks"], "SAP Developer | Menguasai ABAP")
        self.assertEqual(rows[0]["prediksi_sistem"], "Data Analyst")
        self.assertEqual(rows[1]["cuplikan_teks"], "Membuat API")

    def test_one_workbook_with_summary_reads_back_cause_and_analysis(self):
        rows = [{"no": 1, "pemilik": "Andie", "split": "test", "korpus": "primer", "entry_id": "E2", "jenis": "skill",
                 "galat": "FN", "nama": "Perancangan API", "domain": "Backend", "cuplikan_teks": "Membuat API",
                 "label_gold": "Perancangan API", "prediksi_sistem": "", "penyebab": "", "analisis": ""}]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "analisis_galat.xlsx"
            excel.error_workbook(rows).save(path)
            wb = load_workbook(path)
            self.assertEqual(wb.sheetnames, ["Petunjuk", "Isian", "Rekap"])
            self.assertEqual(wb["Rekap"]["B3"].value, '=COUNTIFS(Isian!$B$2:$B$2,$A3,Isian!$C$2:$C$2,"test")')
            wb["Isian"]["M2"], wb["Isian"]["N2"] = "alias belum ada di kamus", "'membuat API' belum jadi alias"
            wb.save(path)
            back = excel._sheet_rows(path)[0]
        self.assertEqual((back["pemilik"], back["penyebab"], back["analisis"]),
                         ("Andie", "alias belum ada di kamus", "'membuat API' belum jadi alias"))


if __name__ == "__main__":
    unittest.main()

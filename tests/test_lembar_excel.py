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


if __name__ == "__main__":
    unittest.main()

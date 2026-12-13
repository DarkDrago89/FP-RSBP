"""Lembar isian dalam format Excel supaya anggota dan penilai mengisi lebih mudah (bisa dikirim lewat chat).

Excel hanya alat kirim: data kerja tetap CSV, jadi `gabung-verifikasi`, `eval-agreement`, dan
`rekap_kewajaran.py` tidak berubah.

    python scripts\\lembar_excel.py ke-excel     # CSV -> data\\annotation\\excel\\*.xlsx
    python scripts\\lembar_excel.py dari-excel   # .xlsx terisi (taruh di folder yang sama) -> CSV semula

Kolom yang diisi diberi warna kuning. Kolom `cek` punya daftar pilihan (ok/BARU/BUANG/nama baku)
tetapi tetap menerima ketikan bebas, misalnya `BARU: nama` atau dua nama baku dipisah `;`.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from rsbp.taxonomy import load_knowledge  # noqa: E402

ANNOTATION = Path("data/annotation")
EXCEL_DIR = ANNOTATION / "excel"
VERIFY_DIR = ANNOTATION / "verifikasi"
MEMBERS = ["Agil", "Andie", "Pradipta", "Hisyam", "Maulana"]
SECOND = ANNOTATION / "anotasi_kedua.csv"
RATING = ANNOTATION / "kewajaran_isian.csv"
RATING_OUT = "kewajaran_penilai1"
DATA_SHEET = "Isian"

FONT = Font(name="Arial", size=10)
BOLD = Font(name="Arial", size=10, bold=True)
HEADER_FILL = PatternFill("solid", fgColor="D9D9D9")
INPUT_FILL = PatternFill("solid", fgColor="FFFF00")
WRAP = Alignment(wrap_text=True, vertical="top")


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _write(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def _data_sheet(wb: Workbook, fields: list[str], rows: list[dict], inputs: set[str], widths: dict) -> object:
    ws = wb.active
    ws.title = DATA_SHEET
    ws.append(fields)
    for row in rows:
        ws.append([row.get(f, "") for f in fields])
    for col, field in enumerate(fields, 1):
        letter = ws.cell(1, col).column_letter
        ws.column_dimensions[letter].width = widths.get(field, 14)
        for r in range(1, len(rows) + 2):
            cell = ws.cell(r, col)
            cell.font, cell.alignment = (BOLD if r == 1 else FONT), WRAP
            cell.number_format = "@"  # teks: "1-5" atau "y" tidak diubah Excel menjadi tanggal/angka
            if r == 1:
                cell.fill = HEADER_FILL
            elif field in inputs:
                cell.fill = INPUT_FILL
    ws.freeze_panes = "A2"
    return ws


def _guide_sheet(wb: Workbook, lines: list[str], example: list[tuple[str, str]]) -> None:
    ws = wb.create_sheet("Petunjuk", 0)
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 28, 90
    ws.append(["Petunjuk pengisian"])
    ws["A1"].font = Font(name="Arial", size=12, bold=True)
    for line in lines:
        ws.append([line])
    ws.append([])
    ws.append(["Contoh pengisian", "(hanya contoh, bukan baris yang dinilai)"])
    for key, value in example:
        ws.append([key, value])
    for row in ws.iter_rows():
        for cell in row:
            if cell.row > 1:
                cell.font = BOLD if cell.value in ("Contoh pengisian",) else FONT
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(len(lines) + 3, 1).font = BOLD


def _dictionary_sheet(wb: Workbook, columns: dict[str, list[str]]) -> dict[str, str]:
    """Tab Kamus: satu kolom per jenis. Kembalikan rentang tiap kolom untuk daftar pilihan."""
    ws = wb.create_sheet("Kamus")
    ranges = {}
    for col, (title, names) in enumerate(columns.items(), 1):
        ws.cell(1, col, title).font = BOLD
        ws.cell(1, col).fill = HEADER_FILL
        for r, name in enumerate(names, 2):
            ws.cell(r, col, name).font = FONT
        letter = ws.cell(1, col).column_letter
        ws.column_dimensions[letter].width = 34
        ranges[title] = f"Kamus!${letter}$2:${letter}${len(names) + 1}"
    ws.freeze_panes = "A2"
    return ranges


def _list_validation(ws, formula: str, cells: list[str], prompt: str, strict: bool = False) -> None:
    if not cells:
        return
    dv = DataValidation(type="list", formula1=formula, allow_blank=True, showErrorMessage=strict,
                        promptTitle="Pilih atau ketik", prompt=prompt, showInputMessage=True)
    ws.add_data_validation(dv)
    for cell in cells:
        dv.add(cell)


def verification_workbook(name: str, rows: list[dict], knowledge) -> Workbook:
    fields = ["no", "jenis", "label_asli", "jumlah", "contoh_entri", "usulan", "kandidat_lain", "alasan",
              "cek", "catatan"]
    wb = Workbook()
    ws = _data_sheet(wb, fields, rows, {"cek", "catatan"},
                     {"no": 5, "jenis": 11, "label_asli": 34, "jumlah": 7, "contoh_entri": 22, "usulan": 30,
                      "kandidat_lain": 26, "alasan": 34, "cek": 30, "catatan": 30})
    special = ["ok", "BARU", "BUANG"]
    columns = {"technology": special + sorted(knowledge.technologies, key=str.casefold),
               "skill": special + sorted(knowledge.skills, key=str.casefold),
               "role": special + ["Unknown"] + sorted(knowledge.roles, key=str.casefold)}
    kinds = {row["jenis"] for row in rows}
    ranges = _dictionary_sheet(wb, {k: v for k, v in columns.items() if k in kinds})
    cek = fields.index("cek") + 1
    for kind, formula in ranges.items():
        cells = [ws.cell(r, cek).coordinate for r, row in enumerate(rows, 2) if row["jenis"] == kind]
        _list_validation(ws, f"={formula}", cells, "ok bila usulan benar; selain itu pilih/ketik keputusan")
    _guide_sheet(wb, [
        f"Lembar verifikasi {name}: {len(rows)} baris di tab Isian.",
        "Baca label_asli (label yang dulu kita tulis) dan usulan (nama baku dari kamus).",
        "Isi kolom kuning `cek`: tulis ok bila usulan benar.",
        "Bila tidak setuju, tulis keputusan pengganti: nama baku dari tab Kamus, BARU (entitas benar tapi "
        "belum ada di kamus), BARU: nama (dengan nama yang lebih rapi), atau BUANG (bukan kebutuhan kerja TI).",
        "Khusus peran: Unknown bila tidak cocok dengan 23 peran kamus. Dua nama baku sekaligus dipisah ;",
        "Kolom `catatan` boleh diisi alasan bila ragu. Jangan mengubah kolom lain atau urutan baris.",
        "Simpan dengan nama file yang sama, lalu kirim balik ke Agil.",
    ], [("label_asli", "Pengembangan frontend dan backend"), ("usulan", "Pengembangan Frontend"),
        ("cek (setuju)", "ok"), ("cek (tidak setuju)", "Pengembangan Frontend;Pengembangan Backend"),
        ("catatan", "labelnya mencakup dua skill")])
    return wb


def second_workbook(rows: list[dict], knowledge) -> Workbook:
    fields = ["entry_id", "split", "source", "title", "text", "gold_technology", "gold_skill", "gold_role",
              "catatan"]
    wb = Workbook()
    ws = _data_sheet(wb, fields, rows, {"gold_technology", "gold_skill", "gold_role", "catatan"},
                     {"entry_id": 18, "split": 7, "source": 12, "title": 22, "text": 70, "gold_technology": 26,
                      "gold_skill": 30, "gold_role": 22, "catatan": 22})
    for r in range(2, len(rows) + 2):
        ws.row_dimensions[r].height = 120
    ranges = _dictionary_sheet(wb, {
        "technology": sorted(knowledge.technologies, key=str.casefold),
        "skill": sorted(knowledge.skills, key=str.casefold),
        "role": ["Unknown"] + sorted(knowledge.roles, key=str.casefold)})
    role_col = fields.index("gold_role") + 1
    _list_validation(ws, f"={ranges['role']}", [ws.cell(r, role_col).coordinate for r in range(2, len(rows) + 2)],
                     "Satu peran dari kamus, atau Unknown bila peran tidak tertulis jelas")
    _guide_sheet(wb, [
        f"Anotasi kedua: {len(rows)} entri di tab Isian. Kerjakan sendiri, tanpa melihat label tim, lembar "
        "verifikasi, atau hasil sistem.",
        "Baca title dan text, lalu isi tiga kolom kuning dengan NAMA BAKU dari tab Kamus (persis sama).",
        "gold_technology dan gold_skill boleh lebih dari satu, dipisah ; tanpa spasi tambahan.",
        "gold_role: satu peran, hanya bila tertulis jelas di judul atau teks. Selain itu Unknown.",
        "Entitas benar yang tidak ada di kamus ditulis di catatan sebagai BARU: nama.",
        "Pedoman lengkap: docs/evaluasi/pedoman-anotasi.md. Simpan dengan nama file yang sama, kirim ke Agil.",
    ], [("text", "Menguasai Python dan SQL, mampu membuat dashboard di Tableau ..."),
        ("gold_technology", "Python;SQL;Tableau"), ("gold_skill", "Visualisasi Data"),
        ("gold_role", "Unknown"), ("catatan", "BARU: Looker Studio")])
    return wb


def rating_workbook(rows: list[dict]) -> Workbook:
    fields = list(rows[0].keys())
    wb = Workbook()
    ws = _data_sheet(wb, fields, rows, {"wajar (y/t/ragu)", "skor 1-5", "komentar"},
                     {"no": 5, "jenis": 11, "item": 46, "keterangan": 46, "wajar (y/t/ragu)": 14,
                      "skor 1-5": 9, "komentar": 40})
    n = len(rows) + 1
    col = {f: ws.cell(1, i).column_letter for i, f in enumerate(fields, 1)}
    _list_validation(ws, '"y,t,ragu"', [f"{col['wajar (y/t/ragu)']}{r}" for r in range(2, n + 1)],
                     "y = wajar, t = tidak wajar, ragu", strict=True)
    _list_validation(ws, '"1,2,3,4,5"', [f"{col['skor 1-5']}{r}" for r in range(2, n + 1)],
                     "1 = sangat tidak masuk akal ... 5 = sangat masuk akal", strict=True)
    _guide_sheet(wb, [
        "Mohon nilai apakah setiap butir di tab Isian masuk akal menurut pengalaman Anda di industri TI.",
        "Isi tiga kolom kuning: wajar (y/t/ragu), skor 1-5, dan komentar (opsional).",
        "Tidak ada jawaban benar atau salah. Gambar jaringan terlampir terpisah.",
        "Simpan dengan nama file yang sama, lalu kirim balik.",
    ], [("item", "#1 PageRank: JavaScript"), ("wajar (y/t/ragu)", "y"), ("skor 1-5", "5"),
        ("komentar", "wajar, JavaScript memang paling banyak diminta untuk web")])
    return wb


def to_excel(out_dir: Path = EXCEL_DIR, knowledge=None) -> dict:
    knowledge = knowledge or load_knowledge()
    made = []
    for name in MEMBERS:
        rows = _read(VERIFY_DIR / f"verifikasi_{name}.csv")
        path = out_dir / f"verifikasi_{name}.xlsx"
        path.parent.mkdir(parents=True, exist_ok=True)
        verification_workbook(name, rows, knowledge).save(path)
        made.append(str(path))
    for builder, path in ((lambda: second_workbook(_read(SECOND), knowledge), out_dir / "anotasi_kedua.xlsx"),
                          (lambda: rating_workbook(_read(RATING)), out_dir / f"{RATING_OUT}.xlsx")):
        builder().save(path)
        made.append(str(path))
    return {"dibuat": made}


def _sheet_rows(path: Path) -> list[dict]:
    wb = load_workbook(path, read_only=True, data_only=True)
    try:  # mode read_only menahan berkas tetap terbuka di Windows sampai ditutup
        values = list(wb[DATA_SHEET].iter_rows(values_only=True))
    finally:
        wb.close()
    header = [str(v) for v in values[0]]
    text = lambda v: "" if v is None else (str(int(v)) if isinstance(v, float) and v.is_integer() else str(v).strip())
    return [dict(zip(header, map(text, row))) for row in values[1:] if any(v not in (None, "") for v in row)]


def from_excel(in_dir: Path = EXCEL_DIR) -> dict:
    """Salin isian dari .xlsx yang sudah kembali ke CSV kerja. Berkas yang belum ada dilewati."""
    targets = [(in_dir / f"verifikasi_{n}.xlsx", VERIFY_DIR / f"verifikasi_{n}.csv") for n in MEMBERS]
    targets += [(in_dir / "anotasi_kedua.xlsx", SECOND), (in_dir / f"{RATING_OUT}.xlsx",
                                                          ANNOTATION / f"{RATING_OUT}.csv")]
    done, skipped = {}, []
    for source, target in targets:
        if not source.exists():
            skipped.append(source.name)
            continue
        rows = _sheet_rows(source)
        filled = {"anotasi_kedua.csv": lambda r: any(r[c] for c in ("gold_technology", "gold_skill", "gold_role")),
                  f"{RATING_OUT}.csv": lambda r: bool(r["wajar (y/t/ragu)"])}.get(target.name, lambda r: bool(r["cek"]))
        count = sum(map(filled, rows))
        if not count:  # lembar yang belum diisi tidak disalin, supaya tidak muncul CSV kosong yang menyesatkan
            skipped.append(f"{source.name} (belum diisi)")
            continue
        _write(target, list(rows[0].keys()), rows)
        done[str(target)] = f"{count}/{len(rows)} baris terisi"
    return {"ditulis": done, "dilewati": skipped}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("perintah", choices=["ke-excel", "dari-excel"])
    parser.add_argument("--force", action="store_true", help="Timpa .xlsx yang sudah ada (ke-excel)")
    args = parser.parse_args()
    if args.perintah == "ke-excel" and any(EXCEL_DIR.glob("*.xlsx")) and not args.force:
        raise SystemExit(f"{EXCEL_DIR} sudah berisi .xlsx; yang mungkin sudah terisi tidak ditimpa tanpa --force.")
    result = to_excel() if args.perintah == "ke-excel" else from_excel()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

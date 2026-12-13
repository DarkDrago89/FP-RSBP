"""Lembar isian dalam format Excel supaya anggota dan penilai mengisi lebih mudah (bisa dikirim lewat chat).

Excel hanya alat kirim: data kerja tetap CSV, jadi `gabung-verifikasi`, `eval-agreement`, dan
`rekap_kewajaran.py` tidak berubah.

    python scripts\\lembar_excel.py ke-excel     # CSV -> data\\annotation\\excel\\*.xlsx
    python scripts\\lembar_excel.py dari-excel   # .xlsx terisi (taruh di folder yang sama) -> CSV semula
    python scripts\\lembar_excel.py galat-ke-excel  # reports\\evaluation\\errors.csv -> analisis_galat.xlsx (satu file, kolom pemilik)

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


ERRORS = Path("reports/evaluation/errors.csv")
PREDICTIONS = Path("data/processed/entry_predictions.csv")
GOLD = ANNOTATION / "anotasi_final.csv"
ERROR_FILE = ANNOTATION / "analisis_galat.csv"
ERROR_XLSX = "analisis_galat.xlsx"
# Pemilik domain level 2 dan irisan peran, sama dengan docs/pembagian-tugas.md (v2).
OWNER_DOMAINS = {
    "Agil": ["Data Analytics", "Business Analysis", "Project Management", "Professional Skills", "Office Tool"],
    "Andie": ["Backend", "Frontend", "UI/UX Design"],
    "Pradipta": ["Data Engineering", "Machine Learning & AI", "Database"],
    "Hisyam": ["DevOps", "Cloud Computing", "Networking & System Administration", "Cybersecurity", "IT Support"],
    "Maulana": ["Programming Language", "Mobile Development", "Quality Assurance", "Enterprise Systems",
                "Software Development"],
}
OWNER_ROLES = {
    "Agil": ["Data Analyst", "Business Analyst", "Project Manager", "Data Annotator"],
    "Andie": ["Backend Developer", "Frontend Developer", "Full Stack Developer", "Web Developer", "UI/UX Designer"],
    "Pradipta": ["Data Engineer", "Data Scientist", "AI/ML Engineer", "Database Administrator"],
    "Hisyam": ["DevOps Engineer", "Cloud Engineer", "Security Engineer", "Network & System Administrator",
               "IT Support Specialist"],
    "Maulana": ["Software Engineer", "Mobile Developer", "QA Engineer", "ERP Developer", "IT Consultant"],
}
CAUSES = ["alias belum ada di kamus", "label gold terlalu deskriptif", "entitas tidak disebut eksplisit",
          "salah cocok alias", "peran ditebak dari domain", "label gold perlu dikoreksi", "lainnya"]
ERROR_FIELDS = ["no", "pemilik", "split", "korpus", "entry_id", "jenis", "galat", "nama", "domain", "cuplikan_teks",
                "label_gold", "prediksi_sistem", "penyebab", "analisis"]


def error_owner(dictionary: Path = Path("resource/dictionaries")) -> tuple[dict, dict]:
    """Nama entitas -> (domain level 2, pemilik); nama peran -> pemilik."""
    parent = {r["name"]: r["parent"] for r in _read(dictionary / "domain.csv")}
    owner_of_domain = {d: o for o, ds in OWNER_DOMAINS.items() for d in ds}

    def climb(domains: str) -> tuple[str, str]:
        for domain in domains.split("|"):  # kategori ganda (mis. ABAP) -> kategori pertama yang bertuan
            seen = domain.strip()
            while seen and seen not in owner_of_domain:
                seen = parent.get(seen, "")
            if seen:
                return seen, owner_of_domain[seen]
        return domains, ""

    entity = {r["name"]: climb(r["category"]) for r in _read(dictionary / "technology.csv")}
    entity.update({r["name"]: climb(r["domain"]) for r in _read(dictionary / "skill.csv")})
    role = {name: o for o, names in OWNER_ROLES.items() for name in names}
    return entity, role


def error_rows(errors: list[dict], gold: dict, predicted: dict, entity: dict, role: dict) -> list[dict]:
    """Satu baris per galat, urut per pemilik (lalu split test dulu), lengkap dengan teks, gold, dan prediksi."""
    column = {"technology": ("gold_technology", "technologies"), "skill": ("gold_skill", "skills"),
              "role": ("gold_role", "role")}
    rows = []
    for e in errors:
        domain, owner = ("(peran)", role.get(e["name"], "")) if e["type"] == "role" else entity.get(e["name"], ("", ""))
        g, p = gold.get(e["entry_id"], {}), predicted.get(e["entry_id"], {})
        gold_col, pred_col = column[e["type"]]
        rows.append({
            "pemilik": owner or "(tanpa pemilik)", "split": e["split"], "korpus": e["corpus"],
            "entry_id": e["entry_id"], "jenis": e["type"], "galat": e["error"], "nama": e["name"], "domain": domain,
            "cuplikan_teks": " ".join(f"{g.get('title', '')} | {g.get('text', '')}".split()).strip(" |")[:400],
            "label_gold": g.get(gold_col, "").replace(";", "; "),
            "prediksi_sistem": p.get(pred_col, "").replace(";", "; "), "penyebab": "", "analisis": ""})
    order = {name: i for i, name in enumerate(MEMBERS)}
    rows.sort(key=lambda r: (order.get(r["pemilik"], len(MEMBERS)), r["split"] != "test", r["jenis"], r["galat"],
                             r["nama"]))
    for i, row in enumerate(rows, 1):
        row["no"] = i
    return rows


def _summary_sheet(wb: Workbook, n: int) -> None:
    """Tab Rekap: jumlah galat per pemilik dan per penyebab (COUNTIFS, ikut berubah saat Isian diisi)."""
    ws = wb.create_sheet("Rekap")
    col = {f: wb[DATA_SHEET].cell(1, i).column_letter for i, f in enumerate(ERROR_FIELDS, 1)}
    rng = lambda f: f"{DATA_SHEET}!${col[f]}$2:${col[f]}${n + 1}"
    ws.append(["Pemilik", "Galat test", "Galat dev", "Total", "Sudah dianalisis"] + CAUSES)
    for i, name in enumerate(MEMBERS, 2):
        crit = f'{rng("pemilik")},$A{i}'
        ws.append([name, f'=COUNTIFS({crit},{rng("split")},"test")', f'=COUNTIFS({crit},{rng("split")},"dev")',
                   f"=B{i}+C{i}", f'=COUNTIFS({crit},{rng("penyebab")},"<>")']
                  + [f'=COUNTIFS({crit},{rng("penyebab")},"{cause}")' for cause in CAUSES])
    last = len(MEMBERS) + 1
    ws.append(["Total"] + [f"=SUM({ws.cell(2, c).column_letter}2:{ws.cell(2, c).column_letter}{last})"
                           for c in range(2, len(CAUSES) + 6)])
    for r in range(1, last + 2):
        for c in range(1, len(CAUSES) + 6):
            cell = ws.cell(r, c)
            cell.font = BOLD if r in (1, last + 1) or c == 1 else FONT
            cell.alignment = WRAP
            if r == 1:
                cell.fill = HEADER_FILL
    ws.column_dimensions["A"].width = 14
    for c in range(2, len(CAUSES) + 6):
        ws.column_dimensions[ws.cell(1, c).column_letter].width = 14
    ws.freeze_panes = "B2"


def error_workbook(rows: list[dict]) -> Workbook:
    wb = Workbook()
    ws = _data_sheet(wb, ERROR_FIELDS, rows, {"penyebab", "analisis"},
                     {"no": 5, "pemilik": 10, "split": 6, "korpus": 9, "entry_id": 18, "jenis": 10, "galat": 7,
                      "nama": 26, "domain": 20, "cuplikan_teks": 60, "label_gold": 34, "prediksi_sistem": 34,
                      "penyebab": 26, "analisis": 44})
    ws.auto_filter.ref = f"A1:{ws.cell(1, len(ERROR_FIELDS)).column_letter}{len(rows) + 1}"
    col = ws.cell(1, ERROR_FIELDS.index("penyebab") + 1).column_letter
    _list_validation(ws, '"' + ",".join(CAUSES) + '"', [f"{col}{r}" for r in range(2, len(rows) + 2)],
                     "Pilih penyebab utama; jelaskan di kolom analisis")
    _summary_sheet(wb, len(rows))
    per = {name: sum(r["pemilik"] == name for r in rows) for name in MEMBERS}
    _guide_sheet(wb, [
        f"Analisis galat: {len(rows)} galat dalam satu tab Isian, diurutkan per pemilik domain "
        "(" + ", ".join(f"{k} {v}" for k, v in per.items()) + "). Saring kolom `pemilik` untuk melihat bagianmu.",
        "FN = label gold menyebut entitas, sistem tidak menemukannya. FP = sistem menemukan, label gold tidak "
        "menyebutnya. Dalam bagian tiap pemilik, baris split test ada di atas.",
        "Baca cuplikan_teks, label_gold, dan prediksi_sistem, lalu isi dua kolom kuning: `penyebab` (pilih dari "
        "daftar) dan `analisis` (satu kalimat alasan).",
        "Penyebab: alias belum ada di kamus (teks menyebutnya dengan kata lain); label gold terlalu deskriptif "
        "(frasa gold tidak mungkin dicocokkan kamus); entitas tidak disebut eksplisit (gold menyimpulkan); salah "
        "cocok alias (sistem menangkap kata yang salah); peran ditebak dari domain; label gold perlu dikoreksi.",
        "Tab Rekap menghitung otomatis jumlah galat dan penyebab per pemilik, untuk subbab analisis galat tiap anggota.",
        "Jangan mengubah label gold, kamus, atau aturan dari lembar ini: split test sudah beku. Cukup catat.",
        "Bisa diunggah ke Google Sheets dan diisi bersama. Setelah selesai, unduh sebagai .xlsx dengan nama "
        f"{ERROR_XLSX} lalu kirim ke Agil.",
    ], [("nama", "Pelaporan Data"), ("galat", "FN"), ("cuplikan_teks", "Menyusun laporan kinerja penjualan bulanan"),
        ("penyebab", "alias belum ada di kamus"),
        ("analisis", "'laporan kinerja' tidak ada di alias Pelaporan Data, sistem hanya mengenal 'membuat laporan'")])
    wb.calculation.fullCalcOnLoad = True
    return wb


def errors_to_excel(out_dir: Path = EXCEL_DIR) -> dict:
    entity, role = error_owner()
    gold = {r["entry_id"]: r for r in _read(GOLD)}
    predicted = {r["entry_id"]: r for r in _read(PREDICTIONS)}
    rows = error_rows(_read(ERRORS), gold, predicted, entity, role)
    path = out_dir / ERROR_XLSX
    path.parent.mkdir(parents=True, exist_ok=True)
    error_workbook(rows).save(path)
    return {"dibuat": str(path), "total_galat": len(rows),
            "per_pemilik": {name: sum(r["pemilik"] == name for r in rows) for name in MEMBERS}}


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
    targets += [(in_dir / ERROR_XLSX, ERROR_FILE)]
    done, skipped = {}, []
    for source, target in targets:
        if not source.exists():
            skipped.append(source.name)
            continue
        rows = _sheet_rows(source)
        filled = {"anotasi_kedua.csv": lambda r: any(r[c] for c in ("gold_technology", "gold_skill", "gold_role")),
                  f"{RATING_OUT}.csv": lambda r: bool(r["wajar (y/t/ragu)"])}.get(target.name, lambda r: bool(r["cek"]))
        if target == ERROR_FILE:
            filled = lambda r: bool(r["penyebab"] or r["analisis"])
        count = sum(map(filled, rows))
        if not count:  # lembar yang belum diisi tidak disalin, supaya tidak muncul CSV kosong yang menyesatkan
            skipped.append(f"{source.name} (belum diisi)")
            continue
        _write(target, list(rows[0].keys()), rows)
        done[str(target)] = f"{count}/{len(rows)} baris terisi"
    return {"ditulis": done, "dilewati": skipped}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("perintah", choices=["ke-excel", "dari-excel", "galat-ke-excel"])
    parser.add_argument("--force", action="store_true", help="Timpa .xlsx yang sudah ada (ke-excel)")
    args = parser.parse_args()
    if args.perintah == "ke-excel" and any(EXCEL_DIR.glob("*.xlsx")) and not args.force:
        raise SystemExit(f"{EXCEL_DIR} sudah berisi .xlsx; yang mungkin sudah terisi tidak ditimpa tanpa --force.")
    if args.perintah == "galat-ke-excel" and (EXCEL_DIR / ERROR_XLSX).exists() and not args.force:
        raise SystemExit("Lembar galat sudah ada; yang mungkin sudah terisi tidak ditimpa tanpa --force.")
    result = {"ke-excel": to_excel, "dari-excel": from_excel, "galat-ke-excel": errors_to_excel}[args.perintah]()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

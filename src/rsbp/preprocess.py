"""Gabungkan korpus primer Mendeley dan korpus tambahan portal menjadi tabel entri.

Bagian Agil (pra-pemrosesan). Unit keluaran adalah *entri*:

- ``sentence``: satu kalimat (Mendeley, atau hasil pemecahan deskripsi Jobstreet).
- ``skill_tags``: satu daftar tag skill per lowongan (Glints, LinkedIn, Techinasia).

Raw tidak diubah. Setiap entri menyimpan ``text`` = potongan persis dari field mentah,
beserta ``raw_start``/``raw_end`` sehingga span evidence dapat ditelusuri balik.
Deduplikasi lowongan memakai URL ternormalisasi (tanpa query/fragment) lalu teks
deskripsi; kalimat identik di dalam lowongan yang sama hanya disimpan sekali.
"""

from __future__ import annotations

import ast
import csv
import hashlib
import json
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

from rsbp.text import clean_display, dedup_key, split_sentences

PRIMARY = Path("resource/mendeley/zzy8v7ggkz-v3/job_sentences.csv")
GLINTS = (
    Path("resource/glints_job_data_with_company.csv"),
    Path("resource/glints_job_data_with_company2.csv"),
    Path("resource/glints_job_data_with_company3.csv"),
)
JOBSTREET = (
    Path("resource/job_list_with_description.csv"),
    Path("resource/job_list_with_description2.csv"),
)
WEBDEV = Path("resource/Dataset_Web Developer.xlsx")

# Judul lowongan portal yang jelas di luar cakupan IT. Dicatat, tidak dihapus diam-diam.
OUT_OF_SCOPE_TITLE = re.compile(
    r"graphic|grafis|fashion|interior|lighting designer|digital marketing|digital advertis"
    r"|marketing|creative designer|visual designer|content creator|copywriter|video editor"
    r"|motion graphic|social media|data entry|admin data|administrasi|\badmin\b|sales"
    r"|illustrator|animator|3d artist|desainer grafis|accounting|finance staff"
    # Tinjauan cakupan 7 Des 2026 (Agil): variasi urutan kata dan pekerjaan non-IT lain.
    r"|entry data|staff warehouse|warehouse staff|staff finance|finance strategic|surveyor"
    r"|data collect|promo specialist|politik|^\s*(?:digital\s+)?designer\s*$",
    re.IGNORECASE,
)
# Pekerjaan non-IT yang tetap dikeluarkan walau judulnya memuat kata kunci IT,
# mis. "Footwear Developer Staff" atau "Mechanical & Electrical Technician Data Center".
HARD_OUT_OF_SCOPE_TITLE = re.compile(
    r"footwear|kurir|courier|drafter|\bhse\b|health safety|electrical technician",
    re.IGNORECASE,
)
# Kata kunci peran IT pada judul menang atas pengecualian, mis. "Sales Data Analyst"
# atau "Salesforce Developer" tetap masuk cakupan.
IT_TITLE = re.compile(
    r"analyst|analis|developer|engineer|programmer|scientist|salesforce|\bit\b"
    r"|ui\s*/?\s*ux|\bux\b|software|devops|odoo|web designer",
    re.IGNORECASE,
)
MIN_POSTING_TEXT_FOR_TEXT_DEDUP = 200

ENTRY_FIELDS = [
    "entry_id", "doc_id", "source", "corpus", "unit", "title", "raw_start", "raw_end",
    "text", "text_clean", "flag", "in_scope",
]
POSTING_FIELDS = [
    "doc_id", "source", "source_file", "row_number", "title", "company", "url_key",
    "unit", "in_scope", "scope_reason", "duplicate_of", "entries",
]


@dataclass
class Posting:
    doc_id: str
    source: str
    source_file: str
    row_number: int
    title: str
    company: str
    url_key: str
    unit: str
    raw_text: str
    flag: str = ""
    in_scope: bool = True
    scope_reason: str = ""
    duplicate_of: str = ""
    entries: list = field(default_factory=list)


def url_key(url: str) -> str:
    parts = urlsplit(url.strip())
    return f"{parts.netloc.lower()}{parts.path.rstrip('/')}"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, strict=True))


def parse_skill_list(value: str) -> list[str]:
    """Kolom ``skills`` Glints berupa literal list Python; baca aman tanpa eval."""
    parsed = ast.literal_eval(value)
    if not isinstance(parsed, list) or not all(isinstance(item, str) for item in parsed):
        raise ValueError(f"Kolom skills bukan list string: {value[:60]!r}")
    return parsed


def load_primary(path: Path = PRIMARY) -> list[Posting]:
    postings = []
    for number, row in enumerate(_read_csv(path), start=2):
        postings.append(Posting(
            doc_id=f"MEN-{row['sent_id']}", source="mendeley", source_file=str(path),
            row_number=number, title="", company="", url_key="", unit="sentence",
            raw_text=row["text"], flag=row["flag"].strip(),
        ))
    return postings


def load_glints(paths=GLINTS) -> list[Posting]:
    postings = []
    for path in paths:
        for number, row in enumerate(_read_csv(path), start=2):
            parse_skill_list(row["skills"])  # validasi format; teks mentah tetap dipakai
            key = url_key(row["link"])
            postings.append(Posting(
                doc_id="GLI-" + key.rsplit("/", 1)[-1][:8], source="glints",
                source_file=str(path), row_number=number, title=row["title"].strip(),
                company=row["company"].strip(), url_key=key, unit="skill_tags",
                raw_text=row["skills"],
            ))
    return postings


def load_jobstreet(paths=JOBSTREET) -> list[Posting]:
    postings = []
    for path in paths:
        for number, row in enumerate(_read_csv(path), start=2):
            key = url_key(row["Link"])
            postings.append(Posting(
                doc_id="JST-" + key.rsplit("/", 1)[-1], source="jobstreet",
                source_file=str(path), row_number=number, title=row["Job Title"].strip(),
                company=row["Company Name"].strip(), url_key=key, unit="sentence",
                raw_text=row["Job Description"],
            ))
    return postings


def load_webdev(path: Path = WEBDEV) -> list[Posting]:
    from openpyxl import load_workbook

    workbook = load_workbook(path, read_only=True, data_only=True)
    sheet = workbook.worksheets[0]
    rows = sheet.iter_rows(values_only=True)
    header = [str(cell).strip() for cell in next(rows)]
    if header != ["Job_Adv", "Job_Title", "Required Skills"]:
        raise ValueError(f"Kolom workbook tidak dikenal: {header}")
    postings = []
    for number, (portal, title, text) in enumerate(rows, start=2):
        portal, title, text = (str(v or "").strip() for v in (portal, title, text))
        unit = "sentence" if portal.lower() == "jobstreet" else "skill_tags"
        postings.append(Posting(
            doc_id=f"WEB-{number:04d}", source=f"webdev_{portal.lower()}",
            source_file=str(path), row_number=number, title=title, company="",
            url_key="", unit=unit, raw_text=text,
        ))
    workbook.close()
    return postings


def deduplicate(postings: list[Posting]) -> Counter:
    """Tandai duplikat: URL sama, baris webdev identik, atau deskripsi panjang identik."""
    reasons = Counter()
    # doc_id dari URL bisa bertabrakan bila awalan UUID sama; jadikan unik lebih dulu.
    used = Counter()
    for posting in postings:
        used[posting.doc_id] += 1
        if used[posting.doc_id] > 1:
            posting.doc_id = f"{posting.doc_id}-{used[posting.doc_id]}"
    seen_url, seen_row, seen_text = {}, {}, {}
    for posting in postings:
        if posting.source == "mendeley":
            continue
        original = None
        if posting.url_key:
            original = seen_url.setdefault(posting.url_key, posting.doc_id)
            reason = "url"
        else:
            row = (posting.source, posting.title.casefold(), dedup_key(posting.raw_text))
            original = seen_row.setdefault(row, posting.doc_id)
            reason = "baris_identik"
        if original == posting.doc_id:
            text = dedup_key(posting.raw_text)
            if len(text) >= MIN_POSTING_TEXT_FOR_TEXT_DEDUP:
                original = seen_text.setdefault(text, posting.doc_id)
                reason = "deskripsi_identik"
        if original != posting.doc_id:
            posting.duplicate_of = original
            reasons[f"{posting.source}:{reason}"] += 1
    return reasons


def apply_scope(postings: list[Posting]) -> None:
    for posting in postings:
        if posting.source == "mendeley":
            posting.scope_reason = "korpus primer IT"
            continue
        hard = HARD_OUT_OF_SCOPE_TITLE.search(posting.title)
        if hard:
            posting.in_scope = False
            posting.scope_reason = f"judul non-IT (keras): {hard.group().lower()}"
            continue
        match = OUT_OF_SCOPE_TITLE.search(posting.title)
        keep = IT_TITLE.search(posting.title)
        if match and not keep:
            posting.in_scope = False
            posting.scope_reason = f"judul non-IT: {match.group().lower()}"
        elif match:
            posting.scope_reason = f"judul IT ({keep.group().lower()}) meski memuat '{match.group().lower()}'"
        else:
            posting.scope_reason = "judul portal tidak dikecualikan"


def build_entries(posting: Posting) -> list[dict]:
    text = posting.raw_text
    if posting.unit == "sentence" and posting.source != "mendeley":
        spans = split_sentences(text)
    else:
        spans = [(0, len(text))] if text.strip() else []
    entries, seen = [], set()
    for index, (start, end) in enumerate(spans, start=1):
        piece = text[start:end]
        key = dedup_key(piece)
        if not key or key in seen:
            continue
        seen.add(key)
        if posting.source == "mendeley":
            entry_id = posting.doc_id
        elif posting.unit == "skill_tags":
            entry_id = f"{posting.doc_id}-T"
        else:
            entry_id = f"{posting.doc_id}-S{index:02d}"
        entries.append({
            "entry_id": entry_id, "doc_id": posting.doc_id, "source": posting.source,
            "corpus": "primer" if posting.source == "mendeley" else "tambahan",
            "unit": posting.unit, "title": posting.title, "raw_start": start,
            "raw_end": end, "text": piece, "text_clean": clean_display(piece),
            "flag": posting.flag, "in_scope": int(posting.in_scope),
        })
    return entries


def _mendeley_groups(path: Path) -> dict:
    return {f"MEN-{row['sent_id']}": row["posting_id_inferred"] for row in _read_csv(path)}


def preprocess(out_dir: Path = Path("data/processed"), report_dir: Path = Path("reports/preprocess"),
               primary: Path = PRIMARY, glints=GLINTS, jobstreet=JOBSTREET,
               webdev: Path | None = WEBDEV) -> dict:
    postings = load_primary(primary) + load_glints(glints) + load_jobstreet(jobstreet)
    if webdev is not None:
        postings += load_webdev(webdev)
    duplicates = deduplicate(postings)
    apply_scope(postings)

    groups = _mendeley_groups(primary)
    entries = []
    for posting in postings:
        if posting.duplicate_of:
            continue
        posting.entries = build_entries(posting)
        for entry in posting.entries:
            if posting.source == "mendeley":
                # Kelompok posting hasil inferensi penerbit, dipakai untuk split evaluasi.
                entry["doc_id"] = "MENP-" + groups[entry["entry_id"]]
            entries.append(entry)

    out_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / "entries.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=ENTRY_FIELDS)
        writer.writeheader()
        writer.writerows(entries)
    with (out_dir / "postings.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=POSTING_FIELDS)
        writer.writeheader()
        for p in postings:
            writer.writerow({
                "doc_id": p.doc_id, "source": p.source, "source_file": p.source_file,
                "row_number": p.row_number, "title": p.title, "company": p.company,
                "url_key": p.url_key, "unit": p.unit, "in_scope": int(p.in_scope),
                "scope_reason": p.scope_reason, "duplicate_of": p.duplicate_of,
                "entries": len(p.entries),
            })

    files = sorted({p.source_file for p in postings})
    summary = {
        "unit": "entry (sentence atau skill_tags)",
        "input_files": {name: sha256(Path(name)) for name in files},
        "rows_read": dict(Counter(p.source for p in postings)),
        "duplicates_dropped": dict(sorted(duplicates.items())),
        "unique_postings": dict(Counter(p.source for p in postings if not p.duplicate_of)),
        "out_of_scope_postings": dict(Counter(
            p.scope_reason for p in postings if not p.duplicate_of and not p.in_scope)),
        "entries_total": len(entries),
        "entries_in_scope": sum(e["in_scope"] for e in entries),
        "entries_by_source": dict(Counter(e["source"] for e in entries if e["in_scope"])),
        "entries_by_unit": dict(Counter(e["unit"] for e in entries if e["in_scope"])),
        "primary_flagged_entries": sum(bool(e["flag"]) for e in entries if e["corpus"] == "primer"),
    }
    (report_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary

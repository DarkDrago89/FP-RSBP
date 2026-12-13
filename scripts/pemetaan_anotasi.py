"""Petakan anotasi berbahasa natural ke nama baku kamus, lalu terapkan keputusan anggota.

Tim mengisi 100 entri split dengan label bebas (frasa bahasa Indonesia, daftar JSON). Skor
P/R/F1 mencocokkan nama baku persis, jadi setiap label unik harus diputuskan dulu oleh anggota:
nama baku, ``BARU`` (entitas benar tetapi tidak ada di kamus), atau ``BUANG``.

    python scripts\\pemetaan_anotasi.py buat       # buat lembar pemetaan + lembar cek peran
    python scripts\\pemetaan_anotasi.py terapkan   # lembar terisi -> data\\annotation\\anotasi_final.csv
    python scripts\\pemetaan_anotasi.py bagi-verifikasi    # usulan belum dicek -> lembar per anggota
    python scripts\\pemetaan_anotasi.py gabung-verifikasi  # lembar per anggota terisi -> lembar pemetaan
    python scripts\\pemetaan_anotasi.py sampel-kedua       # 20 entri kosong untuk anotator kedua

Usulan di lembar hanya hasil pencocokan string atas LABEL ANGGOTA (bukan atas teks lowongan dan
bukan prediksi sistem): nama/alias kamus yang persis sama diisi otomatis, sisanya diberi kandidat
dan kolom ``keputusan`` dibiarkan kosong untuk diisi anggota.
"""

from __future__ import annotations

import argparse
import csv
import difflib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from rsbp.taxonomy import load_knowledge  # noqa: E402

ANNOTATION = Path("data/annotation")
SOURCE = ANNOTATION / "anotasi_bahasa_natural.csv"
MAPPING = ANNOTATION / "pemetaan_label.csv"
ROLE_CHECK = ANNOTATION / "cek_peran_tebakan.csv"
OUTPUT = ANNOTATION / "anotasi_final.csv"

COLUMNS = {"technology": "gold_technology", "skill": "gold_skill", "role": "gold_role"}
FIELDS = ["entry_id", "split", "source", "title", "text", "gold_technology", "gold_skill", "gold_role", "catatan"]
MAPPING_FIELDS = ["jenis", "label_asli", "jumlah", "contoh_entri", "usulan", "kandidat_lain",
                  "dasar_usulan", "keputusan", "catatan_keputusan"]
ROLE_FIELDS = ["entry_id", "split", "cuplikan_teks", "gold_role_asli", "petunjuk", "keputusan"]
SPECIAL = {"BARU", "BUANG"}

# Normalisasi kata untuk mencari kandidat (bukan untuk memutuskan): sinonim umum di label anggota.
WORD_MAP = {
    "pengelolaan": "manajemen", "manajemen": "manajemen", "database": "basis data", "db": "basis data",
    "pengembangan": "pengembangan", "development": "pengembangan", "aplikasi": "aplikasi",
    "website": "web", "situs": "web", "pengujian": "pengujian", "testing": "pengujian",
    "analisa": "analisis", "laporan": "pelaporan", "penyusunan": "", "pembuatan": "",
    "statistik": "statistika", "dokumentasi": "dokumentasi", "kolaborasi": "kerja sama",
    "kerjasama": "kerja sama", "perbaikan": "", "kesalahan": "debugging", "program": "",
    "infrastruktur": "server", "kinerja": "performa", "optimasi": "optimasi",
}
STOPWORDS = {"dan", "yang", "dengan", "menggunakan", "secara", "untuk", "di", "dalam", "serta",
             "atau", "pada", "kemampuan", "terhadap", "antar", "lintas"}

# Kata peran Indonesia -> Inggris, supaya label seperti "Pengembang Frontend" dapat dicocokkan
# dengan pola judul di jobrole.csv. Urutan kata tidak dipakai (perbandingan himpunan kata).
ROLE_WORDS = {
    "pengembang": "developer", "insinyur": "engineer", "analis": "analyst", "desainer": "designer",
    "spesialis": "specialist", "dukungan": "support", "teknisi": "support", "ti": "it",
    "jaringan": "network", "sistem": "system", "perangkat": "software", "lunak": "", "aplikasi": "",
    "manajer": "manager", "proyek": "project", "konsultan": "consultant", "bisnis": "business",
    "website": "web", "programmer": "developer", "administrator": "administrator",
}
ROLE_NOUNS = re.compile(r"\b(developer|engineer|analyst|programmer|administrator|admin|designer|"
                        r"specialist|technician|consultant|manager|pengembang|analis|teknisi|staf|staff)\b",
                        re.IGNORECASE)


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _write(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:  # BOM: dibuka rapi di Excel
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def parse_labels(value: str) -> list[str]:
    """Label anggota: daftar JSON (``["A", "B"]``) atau teks dipisah ``;``. Urutan dipertahankan."""
    value = (value or "").strip()
    if value.startswith("["):
        items = json.loads(value)
    else:
        items = value.split(";")
    seen, out = set(), []
    for item in items:
        item = " ".join(str(item).split())
        if item and item.casefold() not in seen:
            seen.add(item.casefold())
            out.append(item)
    return out


def _tokens(text: str, words: dict) -> set[str]:
    out = set()
    for word in re.findall(r"[a-z0-9+#./]+", text.casefold()):
        mapped = words.get(word, word)
        out.update(part for part in mapped.split() if part and part not in STOPWORDS)
    return out


class Vocabulary:
    """Nama baku dan alias per jenis, dibaca dari kamus (resource/dictionaries)."""

    def __init__(self, knowledge=None):
        knowledge = knowledge or load_knowledge()
        self.names = {"technology": {n.casefold(): n for n in knowledge.technologies},
                      "skill": {n.casefold(): n for n in knowledge.skills},
                      "role": {n.casefold(): n for n in knowledge.roles}}
        self.aliases = {"technology": {}, "skill": {}, "role": {}}
        for kind, table in (("technology", knowledge.technologies), ("skill", knowledge.skills)):
            for entity in table.values():
                for alias in [entity.name, *entity.aliases]:
                    self.aliases[kind].setdefault(" ".join(alias.casefold().split()), entity.name)
        # Bobot IDF kata alias: kata umum ("pengembangan", "analisis") tidak boleh menentukan kandidat.
        self.alias_tokens = {kind: {alias: _tokens(alias, WORD_MAP) for alias in table}
                             for kind, table in self.aliases.items()}
        self.idf = {}
        for kind, table in self.aliases.items():
            per_entity = defaultdict(set)
            for alias, name in table.items():
                per_entity[name] |= self.alias_tokens[kind][alias]
            df = Counter(t for tokens in per_entity.values() for t in tokens)
            total = max(len(per_entity), 1)
            self.idf[kind] = defaultdict(lambda total=total: math.log(total + 1),
                                         {t: math.log((total + 1) / n) for t, n in df.items()})
        self.role_patterns = {role.name: [role.name.casefold(), *role.title_patterns]
                              for role in knowledge.roles.values()}

    def canonical(self, kind: str, value: str) -> str | None:
        key = " ".join(value.casefold().split())
        return self.names[kind].get(key) or self.aliases[kind].get(key)

    def suggest(self, kind: str, label: str) -> tuple[str, list[str], str]:
        """Kembalikan (usulan, kandidat_lain, dasar). Usulan kosong bila tidak ada kandidat."""
        exact = self.canonical(kind, label)
        if exact:
            basis = "nama baku" if label.casefold() == exact.casefold() else "alias di kamus"
            return exact, [], basis
        if kind == "role":
            return self._suggest_role(label)
        scored = Counter()
        label_tokens = _tokens(label, WORD_MAP)
        for alias, name in self.aliases[kind].items():
            alias_tokens = self.alias_tokens[kind][alias]
            union = label_tokens | alias_tokens
            if label_tokens & alias_tokens:
                overlap = (sum(self.idf[kind][t] for t in label_tokens & alias_tokens)
                           / sum(self.idf[kind][t] for t in union))
                if overlap >= 0.3:
                    scored[name] = max(scored[name], round(overlap, 3))
        if len(label) >= 5:  # ejaan mirip hanya untuk label panjang; "IPOS" bukan "iOS"
            for alias in difflib.get_close_matches(label.casefold(), list(self.aliases[kind]), n=3, cutoff=0.88):
                name = self.aliases[kind][alias]
                scored[name] = max(scored[name], 0.88)
        ranked = [name for name, _ in sorted(scored.items(), key=lambda item: (-item[1], item[0]))][:4]
        if not ranked:
            return "", [], "tidak ada kandidat; BARU atau BUANG?"
        return ranked[0], ranked[1:], "kemiripan kata (perlu dicek)"

    def _suggest_role(self, label: str) -> tuple[str, list[str], str]:
        label_tokens = _tokens(label, ROLE_WORDS)
        scored = Counter()
        for role, patterns in self.role_patterns.items():
            for pattern in patterns:
                pattern_tokens = _tokens(pattern, {})
                if pattern_tokens and pattern_tokens <= label_tokens:
                    scored[role] = max(scored[role], len(pattern_tokens) / len(label_tokens))
        ranked = [name for name, _ in sorted(scored.items(), key=lambda item: (-item[1], item[0]))][:3]
        if not ranked:
            return "", [], "tidak ada peran kamus yang cocok; Unknown?"
        return ranked[0], ranked[1:], "terjemahan kata peran (perlu dicek)"


def build(source: Path = SOURCE, mapping_path: Path = MAPPING, role_path: Path = ROLE_CHECK,
          vocab: Vocabulary | None = None) -> dict:
    vocab = vocab or Vocabulary()
    rows = _read(source)
    counts, examples = defaultdict(Counter), defaultdict(lambda: defaultdict(list))
    shown = defaultdict(dict)
    for row in rows:
        for kind, column in COLUMNS.items():
            labels = [row[column].strip()] if kind == "role" else parse_labels(row[column])
            for label in labels:
                if not label:
                    continue
                key = label.casefold()
                shown[kind].setdefault(key, label)
                counts[kind][key] += 1
                examples[kind][key].append(row["entry_id"])
    sheet = []
    for kind in COLUMNS:
        for key, n in sorted(counts[kind].items(), key=lambda item: (-item[1], item[0])):
            label = shown[kind][key]
            usulan, lain, dasar = vocab.suggest(kind, label)
            sheet.append({"jenis": kind, "label_asli": label, "jumlah": n,
                          "contoh_entri": ";".join(examples[kind][key][:3]), "usulan": usulan,
                          "kandidat_lain": ";".join(lain), "dasar_usulan": dasar,
                          "keputusan": usulan if dasar in ("nama baku", "alias di kamus") else "",
                          "catatan_keputusan": ""})
    _write(mapping_path, MAPPING_FIELDS, sheet)

    role_rows = []
    for row in rows:
        if row["title"].strip():
            continue
        hint = sorted({m.group().lower() for m in ROLE_NOUNS.finditer(row["text"])})
        role_rows.append({"entry_id": row["entry_id"], "split": row["split"],
                          "cuplikan_teks": " ".join(row["text"].split())[:220],
                          "gold_role_asli": row["gold_role"],
                          "petunjuk": ("teks menyebut: " + ", ".join(hint)) if hint
                          else "tidak ada kata peran di teks -> pedoman: Unknown",
                          "keputusan": ""})
    _write(role_path, ROLE_FIELDS, role_rows)
    todo = Counter(r["jenis"] for r in sheet if not r["keputusan"])
    return {"labels": len(sheet), "per_jenis": dict(Counter(r["jenis"] for r in sheet)),
            "otomatis": sum(bool(r["keputusan"]) for r in sheet), "perlu_keputusan": dict(todo),
            "peran_tanpa_judul": len(role_rows), "mapping": str(mapping_path), "role_check": str(role_path)}


def _decision(vocab: Vocabulary, kind: str, value: str) -> tuple[list[str], list[str], str | None]:
    """Uraikan keputusan -> (nama_baku, entitas_baru, galat)."""
    names, new = [], []
    for part in [p.strip() for p in value.split(";") if p.strip()]:
        upper = part.upper()
        if upper == "BUANG":
            continue
        if upper.startswith("BARU"):
            new.append(part.split(":", 1)[1].strip() if ":" in part else "")
            continue
        if kind == "role" and part.casefold() == "unknown":
            names.append("Unknown")
            continue
        name = vocab.names[kind].get(part.casefold())
        if not name:
            return [], [], f"{part!r} bukan nama baku {kind}"
        names.append(name)
    return names, new, None


def apply(source: Path = SOURCE, mapping_path: Path = MAPPING, role_path: Path = ROLE_CHECK,
          out_path: Path = OUTPUT, vocab: Vocabulary | None = None) -> dict:
    vocab = vocab or Vocabulary()
    decisions, problems = {}, []
    for row in _read(mapping_path):
        value = row["keputusan"].strip()
        if not value:
            problems.append(f"{row['jenis']} {row['label_asli']!r}: keputusan kosong")
            continue
        names, new, error = _decision(vocab, row["jenis"], value)
        if error:
            problems.append(f"{row['jenis']} {row['label_asli']!r}: {error}")
            continue
        new = [n or row["label_asli"] for n in new]
        decisions[(row["jenis"], row["label_asli"].casefold())] = (names, new)
    roles = {}
    for row in _read(role_path):
        value = row["keputusan"].strip().casefold()
        if value not in ("unknown", "pertahankan"):
            problems.append(f"peran {row['entry_id']}: keputusan harus 'Unknown' atau 'pertahankan'")
        roles[row["entry_id"]] = value
    if problems:
        return {"ok": False, "problems": problems}

    out, stats = [], Counter()
    for row in _read(source):
        result = {field: row.get(field, "") for field in FIELDS}
        new_entities = []
        for kind, column in COLUMNS.items():
            labels = [row[column].strip()] if kind == "role" else parse_labels(row[column])
            names = []
            for label in labels:
                if not label:
                    continue
                mapped, new = decisions[(kind, label.casefold())]
                names += [n for n in mapped if n not in names]
                new_entities += new
                stats[f"{kind}_dibuang"] += not mapped and not new
            if kind == "role":
                if roles.get(row["entry_id"]) == "unknown" or not names:
                    names = ["Unknown"]
                names = names[:1]
            result[column] = ";".join(names)
        notes = [f"BARU: {n}" for n in dict.fromkeys(new_entities)]
        stats["baru"] += len(notes)
        original = row.get("catatan", "").replace(";", ",").strip()
        result["catatan"] = ";".join(notes + ([original] if original else []))
        out.append(result)
    _write(out_path, FIELDS, out)
    stats["peran_unknown"] = sum(r["gold_role"] == "Unknown" for r in out)
    return {"ok": True, "rows": len(out), "output": str(out_path), **dict(stats)}


VERIFY_DIR = ANNOTATION / "verifikasi"
VERIFY_DOC = Path("docs/evaluasi/verifikasi-pemetaan.md")
VERIFY_FIELDS = ["no", "jenis", "label_asli", "jumlah", "contoh_entri", "usulan", "kandidat_lain", "alasan",
                 "cek", "catatan"]
PENDING = "diisi Claude"
# Satu orang memegang teknologi + peran; skill dibagi rata dan berurutan per usulan, supaya label
# yang diputuskan sama (mis. semua BUANG) diperiksa orang yang sama dan keputusannya konsisten.
VERIFIER_OTHER = "Agil"
VERIFIERS_SKILL = ["Andie", "Pradipta", "Hisyam", "Maulana"]
SECOND_SAMPLE = ANNOTATION / "anotasi_kedua.csv"


def split_verification(mapping_path: Path = MAPPING, out_dir: Path = VERIFY_DIR,
                       doc_path: Path | None = VERIFY_DOC) -> dict:
    """Bagi baris yang belum diverifikasi ke lembar per anggota (+ satu dokumen Markdown untuk dibaca)."""
    pending = [row for row in _read(mapping_path) if row["catatan_keputusan"].startswith(PENDING)]
    other = [row for row in pending if row["jenis"] != "skill"]
    skills = sorted((row for row in pending if row["jenis"] == "skill"),
                    key=lambda r: (r["keputusan"].casefold(), r["label_asli"].casefold()))
    size = -(-len(skills) // len(VERIFIERS_SKILL))
    plan = {VERIFIER_OTHER: other}
    plan.update({name: skills[i * size:(i + 1) * size] for i, name in enumerate(VERIFIERS_SKILL)})
    sheets = {}
    for name, rows in plan.items():
        sheets[name] = [{"no": i, "jenis": row["jenis"], "label_asli": row["label_asli"], "jumlah": row["jumlah"],
                         "contoh_entri": row["contoh_entri"], "usulan": row["keputusan"],
                         "kandidat_lain": row["kandidat_lain"],
                         "alasan": row["catatan_keputusan"].partition(":")[2].strip(), "cek": "", "catatan": ""}
                        for i, row in enumerate(rows, 1)]
        _write(out_dir / f"verifikasi_{name}.csv", VERIFY_FIELDS, sheets[name])
    if doc_path is not None:
        doc_path.parent.mkdir(parents=True, exist_ok=True)
        doc_path.write_text(_verification_markdown(sheets), encoding="utf-8")
    return {"per_anggota": {name: len(rows) for name, rows in sheets.items()}, "folder": str(out_dir),
            "dokumen": str(doc_path) if doc_path else None}


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ") or "–"


def _verification_markdown(sheets: dict) -> str:
    lines = ["# Daftar verifikasi pemetaan label", "",
             "Isi kolom `cek` di `data/annotation/verifikasi/verifikasi_<Nama>.csv`: tulis `ok` bila usulan",
             "benar, atau tulis keputusan pengganti (nama baku dari kamus, `BARU`, `BARU: nama`, `BUANG`, atau",
             "`Unknown` untuk peran). Panduan lengkap: `docs/evaluasi/pemetaan-label.md`.", "",
             "| Anggota | Jumlah baris |", "| --- | ---: |"]
    lines += [f"| {name} | {len(rows)} |" for name, rows in sheets.items()]
    for name, rows in sheets.items():
        lines += ["", f"## {name} ({len(rows)} baris)", "",
                  "| No | Jenis | Label asli | Usulan | Alasan / kandidat lain |", "| ---: | --- | --- | --- | --- |"]
        for row in rows:
            note = "; ".join(part for part in (row["alasan"], row["kandidat_lain"] and
                                                f"kandidat: {row['kandidat_lain']}") if part)
            lines.append(f"| {row['no']} | {row['jenis']} | {_cell(row['label_asli'])} | **{_cell(row['usulan'])}** "
                         f"| {_cell(note)} |")
    return "\n".join(lines) + "\n"


def merge_verification(mapping_path: Path = MAPPING, sheet_dir: Path = VERIFY_DIR,
                       vocab: Vocabulary | None = None) -> dict:
    """Tulis hasil cek anggota kembali ke lembar pemetaan. Tidak menulis apa pun bila ada yang kosong/salah."""
    vocab = vocab or Vocabulary()
    mapping = _read(mapping_path)
    index = {(row["jenis"], row["label_asli"]): row for row in mapping}
    problems, updates = [], {}
    for name in [VERIFIER_OTHER] + VERIFIERS_SKILL:
        path = sheet_dir / f"verifikasi_{name}.csv"
        if not path.exists():
            problems.append(f"{path.name} tidak ada")
            continue
        for row in _read(path):
            key, value = (row["jenis"], row["label_asli"]), row["cek"].strip()
            where = f"{path.name} no {row['no']} ({row['label_asli']!r})"
            if key not in index:
                problems.append(f"{where}: label tidak ada di lembar pemetaan")
            elif not value:
                problems.append(f"{where}: kolom cek kosong")
            elif value.casefold() == "ok":
                updates[key] = (row["usulan"], f"diverifikasi {name}")
            else:
                error = _decision(vocab, row["jenis"], value)[2]
                if error:
                    problems.append(f"{where}: {error}")
                else:
                    updates[key] = (value, f"diubah {name} (usulan: {row['usulan']})")
    missing = [f"{k[0]} {k[1]!r}" for k, row in index.items()
               if row["catatan_keputusan"].startswith(PENDING) and k not in updates]
    if missing and not problems:
        problems.append(f"{len(missing)} baris belum ada di lembar mana pun, mis. {missing[:3]}")
    if problems:
        return {"ok": False, "problems": problems}
    for key, (decision, note) in updates.items():
        index[key]["keputusan"], index[key]["catatan_keputusan"] = decision, note
    _write(mapping_path, MAPPING_FIELDS, mapping)
    changed = Counter(note.split()[1] for _, note in updates.values() if note.startswith("diubah"))
    return {"ok": True, "diverifikasi": len(updates), "diubah": sum(changed.values()),
            "diubah_per_anggota": dict(changed), "lembar": str(mapping_path)}


def second_sample(template_path: Path = ANNOTATION / "anotasi_template.csv",
                  split_path: Path = ANNOTATION / "split.csv", out_path: Path = SECOND_SAMPLE,
                  per_stratum: int = 5, seed: int = 42) -> dict:
    """20 entri (5 per split x korpus) untuk dilabeli ulang oleh anotator kedua, kolom label kosong."""
    import random

    corpus = {row["entry_id"]: (row["split"], row["corpus"]) for row in _read(split_path)}
    template = {row["entry_id"]: row for row in _read(template_path)}
    rng = random.Random(seed)
    chosen = []
    for stratum in sorted(set(corpus.values())):
        ids = sorted(e for e, s in corpus.items() if s == stratum)
        chosen += rng.sample(ids, per_stratum)
    rows = [{**{f: template[e].get(f, "") for f in FIELDS}, "gold_technology": "", "gold_skill": "",
             "gold_role": "", "catatan": ""} for e in sorted(chosen)]
    _write(out_path, FIELDS, rows)
    return {"entri": len(rows), "per_strata": per_stratum, "seed": seed, "output": str(out_path)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("perintah", choices=["buat", "terapkan", "bagi-verifikasi", "gabung-verifikasi",
                                             "sampel-kedua"])
    parser.add_argument("--force", action="store_true", help="Timpa lembar verifikasi/sampel yang sudah ada")
    parser.add_argument("--sumber", type=Path, default=SOURCE)
    parser.add_argument("--keluaran", type=Path, default=OUTPUT)
    args = parser.parse_args()
    guarded = {"bagi-verifikasi": VERIFY_DIR, "sampel-kedua": SECOND_SAMPLE}
    if args.perintah in guarded and guarded[args.perintah].exists() and not args.force:
        raise SystemExit(f"{guarded[args.perintah]} sudah ada; lembar yang mungkin sudah diisi tidak ditimpa "
                         "tanpa --force.")
    if args.perintah == "buat":
        result = build(args.sumber)
    elif args.perintah == "bagi-verifikasi":
        result = split_verification()
    elif args.perintah == "gabung-verifikasi":
        result = merge_verification()
    elif args.perintah == "sampel-kedua":
        result = second_sample()
    else:
        result = apply(args.sumber, out_path=args.keluaran)
        if result["ok"]:
            from rsbp.evaluate import validate_annotation
            check = validate_annotation(args.keluaran)
            result["validasi"] = {k: check[k] for k in ("ok", "rows", "missing_entries", "unknown_names",
                                                        "new_entities_noted")}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())

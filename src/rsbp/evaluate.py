"""Split evaluasi, paket anotasi manual, kesepakatan anotator, dan skor P/R/F1.

Bagian Agil (koordinator evaluasi). Aturan yang dijaga:

- Split dibuat SEKALI (seed=42) sebelum kamus dituning; berkas split tidak ditimpa
  kecuali ``--force``. Satu entri per kelompok lowongan sehingga tidak ada kebocoran
  kelompok posting antara split pengembangan dan evaluasi tertahan.
- Template anotasi tidak memuat prediksi sistem agar anotator tidak terjangkar.
- Skor hanya dihitung dari label emas yang diisi manusia; tidak ada skor buatan.
"""

from __future__ import annotations

import csv
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

ANNOTATION_DIR = Path("data/annotation")
LABEL_COLUMNS = {"technology": "gold_technology", "skill": "gold_skill", "role": "gold_role"}
TEMPLATE_FIELDS = ["entry_id", "split", "source", "title", "text", "gold_technology",
                   "gold_skill", "gold_role", "catatan"]
HARD_CASE = re.compile(
    r"c\+\+|c#|\.net|node\.?js|javascript|\bjava\b|\bgo\b|golang|\br\b|\bc\b|\bjs\b"
    r"|lavarel|postgree|react j s|node j s",
    re.IGNORECASE,
)


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _write(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def make_split(entries_path: Path = Path("data/processed/entries.csv"), out_dir: Path = ANNOTATION_DIR,
               total: int = 100, dev: int = 60, seed: int = 42, force: bool = False) -> dict:
    """Sampel 100 entri (50 primer + 50 tambahan), satu entri per kelompok, 60 dev / 40 test."""
    split_path = out_dir / "split.csv"
    if split_path.exists() and not force:
        raise ValueError(f"{split_path} sudah ada. Split tidak ditimpa tanpa --force.")
    entries = [e for e in _read(entries_path) if e["in_scope"] == "1"]
    rng = random.Random(seed)
    chosen = []
    half = total // 2
    for corpus, quota in (("primer", half), ("tambahan", total - half)):
        by_group = defaultdict(list)
        for entry in entries:
            if entry["corpus"] == corpus:
                by_group[entry["doc_id"]].append(entry)
        groups = sorted(by_group)
        rng.shuffle(groups)
        picked = [rng.choice(sorted(by_group[g], key=lambda e: e["entry_id"])) for g in groups[:quota]]
        rng.shuffle(picked)
        dev_quota = round(quota * dev / total)
        for index, entry in enumerate(picked):
            chosen.append({**entry, "split": "dev" if index < dev_quota else "test"})

    chosen.sort(key=lambda e: (e["split"], e["entry_id"]))
    _write(split_path, ["entry_id", "doc_id", "source", "corpus", "split"], chosen)
    template = [{**e, "text": e["text_clean"]} for e in chosen]
    _write(out_dir / "anotasi_template.csv", TEMPLATE_FIELDS, template)

    used_groups = {e["doc_id"] for e in chosen}
    hard = [e for e in entries if e["doc_id"] not in used_groups
            and (e["flag"] or HARD_CASE.search(e["text_clean"]))]
    hard = sorted(hard, key=lambda e: e["entry_id"])
    rng.shuffle(hard)
    hard = sorted(hard[:40], key=lambda e: e["entry_id"])
    _write(out_dir / "kasus_sulit_template.csv", TEMPLATE_FIELDS,
           [{**e, "split": "hard", "text": e["text_clean"]} for e in hard])
    return {
        "seed": seed,
        "entries": len(chosen),
        "split": dict(Counter(e["split"] for e in chosen)),
        "corpus_by_split": {s: dict(Counter(e["corpus"] for e in chosen if e["split"] == s))
                            for s in ("dev", "test")},
        "distinct_groups": len(used_groups),
        "hard_cases": len(hard),
    }


def _labels(value: str) -> set[str]:
    labels = {part.strip() for part in (value or "").split(";") if part.strip()}
    return {label for label in labels if label.casefold() != "unknown"}


def predictions(path: Path = Path("data/processed/entry_predictions.csv")) -> dict:
    rows = _read(path)
    return {row["entry_id"]: {"technology": _labels(row["technologies"]),
                              "skill": _labels(row["skills"]), "role": _labels(row["role"])}
            for row in rows}


def gold_labels(path: Path) -> dict:
    rows = _read(path)
    missing = [c for c in LABEL_COLUMNS.values() if rows and c not in rows[0]]
    if missing:
        raise ValueError(f"Kolom label emas hilang: {missing}")
    return {row["entry_id"]: {"split": row.get("split", ""),
                              **{kind: _labels(row[col]) for kind, col in LABEL_COLUMNS.items()}}
            for row in rows}


def _prf(tp: int, fp: int, fn: int) -> dict:
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    f1 = (2 * precision * recall / (precision + recall)
          if precision is not None and recall is not None and precision + recall else None)
    return {"tp": tp, "fp": fp, "fn": fn, "precision": precision, "recall": recall, "f1": f1}


def score(gold: dict, predicted: dict, split: str | None = None) -> tuple[dict, list[dict]]:
    """Pencocokan himpunan nama baku per entri. Entri tanpa prediksi dihitung kosong."""
    counts = {kind: Counter() for kind in LABEL_COLUMNS}
    errors = []
    selected = [(eid, g) for eid, g in gold.items() if split is None or g["split"] == split]
    if not selected:
        raise ValueError(f"Tidak ada entri berlabel untuk split {split!r}.")
    for entry_id, labels in selected:
        system = predicted.get(entry_id, {kind: set() for kind in LABEL_COLUMNS})
        for kind in LABEL_COLUMNS:
            tp = labels[kind] & system[kind]
            fp = system[kind] - labels[kind]
            fn = labels[kind] - system[kind]
            counts[kind].update(tp=len(tp), fp=len(fp), fn=len(fn))
            for name in sorted(fp):
                errors.append({"entry_id": entry_id, "type": kind, "error": "FP", "name": name})
            for name in sorted(fn):
                errors.append({"entry_id": entry_id, "type": kind, "error": "FN", "name": name})
    result = {kind: _prf(c["tp"], c["fp"], c["fn"]) for kind, c in counts.items()}
    entity = counts["technology"] + counts["skill"]
    result["micro_entity"] = _prf(entity["tp"], entity["fp"], entity["fn"])
    result["entries"] = len(selected)
    return result, errors


def _entity_counts(gold: dict, predicted: dict, entry_id: str) -> tuple[int, int, int]:
    """TP/FP/FN Technology+Skill satu entri (dasar micro-average dan bootstrap)."""
    labels = gold[entry_id]
    system = predicted.get(entry_id, {kind: set() for kind in LABEL_COLUMNS})
    tp = fp = fn = 0
    for kind in ("technology", "skill"):
        tp += len(labels[kind] & system[kind])
        fp += len(system[kind] - labels[kind])
        fn += len(labels[kind] - system[kind])
    return tp, fp, fn


def bootstrap_f1(gold: dict, predicted: dict, entry_ids: list[str], rounds: int = 1000,
                 seed: int = 42) -> dict:
    """Interval persentil 95% untuk micro-F1 entitas dengan resampling ENTRI (bukan penyebutan).

    Entri adalah unit sampling di split, jadi entri yang diambil ulang membawa seluruh labelnya.
    Ulangan yang F1-nya tak terdefinisi (tanpa positif sama sekali) tidak dihitung.
    """
    rng = random.Random(seed)
    per_entry = [_entity_counts(gold, predicted, e) for e in sorted(entry_ids)]
    values = []
    for _ in range(rounds):
        tp = fp = fn = 0
        for _ in per_entry:
            a, b, c = per_entry[rng.randrange(len(per_entry))]
            tp, fp, fn = tp + a, fp + b, fn + c
        f1 = _prf(tp, fp, fn)["f1"]
        if f1 is not None:
            values.append(f1)
    if not values:
        return {"lower": None, "upper": None, "rounds": rounds, "valid_rounds": 0, "seed": seed}
    values.sort()
    pick = lambda q: values[min(len(values) - 1, int(q * len(values)))]
    return {"lower": pick(0.025), "upper": pick(0.975), "rounds": rounds,
            "valid_rounds": len(values), "seed": seed}


def agreement(path_a: Path, path_b: Path, out_dir: Path | None = None) -> dict:
    """Kesepakatan dua anotator (F1 antar-anotator per jenis) sebelum adjudikasi.

    Bila ``out_dir`` diberikan, hasil disimpan ke ``agreement.json`` dan ``disagreements.csv``
    supaya angka untuk laporan tidak perlu disalin dari layar.
    """
    a, b = gold_labels(path_a), gold_labels(path_b)
    shared = sorted(set(a) & set(b))
    if not shared:
        raise ValueError("Kedua berkas anotasi tidak memiliki entry_id yang sama.")
    result, disagreements = {}, []
    for kind in LABEL_COLUMNS:
        tp = fp = fn = 0
        for entry_id in shared:
            left, right = a[entry_id][kind], b[entry_id][kind]
            tp += len(left & right)
            fp += len(right - left)
            fn += len(left - right)
            if left != right:
                disagreements.append({"entry_id": entry_id, "type": kind,
                                      "anotator_a": ";".join(sorted(left)),
                                      "anotator_b": ";".join(sorted(right))})
        result[kind] = _prf(tp, fp, fn)["f1"]
    report = {"entries": len(shared), "pairwise_f1": result, "disagreements": disagreements}
    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        summary = {k: v for k, v in report.items() if k != "disagreements"}
        summary["disagreement_count"] = len(disagreements)
        (out_dir / "agreement.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        _write(out_dir / "disagreements.csv", ["entry_id", "type", "anotator_a", "anotator_b"], disagreements)
    return report


def run_scoring(gold_path: Path, predictions_path: Path = Path("data/processed/entry_predictions.csv"),
                report_dir: Path = Path("reports/evaluation"), split_path: Path = ANNOTATION_DIR / "split.csv",
                rounds: int = 1000, seed: int = 42) -> dict:
    """Skor per split, dipecah per korpus (primer/tambahan), plus interval bootstrap micro-F1.

    AGENTS.md mewajibkan hasil "primer saja" ikut dilaporkan; korpus diambil dari ``split.csv``.
    Entri yang tidak ada di split (mis. kasus sulit) diberi korpus ``di_luar_split``.
    """
    gold = gold_labels(gold_path)
    unlabeled = [eid for eid, g in gold.items()
                 if not any(g[kind] for kind in LABEL_COLUMNS)]
    predicted = predictions(predictions_path)
    corpus = {r["entry_id"]: r["corpus"] for r in _read(split_path)} if split_path.exists() else {}
    corpus_of = lambda entry_id: corpus.get(entry_id, "di_luar_split")
    report = {"gold_file": str(gold_path), "entries_without_any_gold_label": len(unlabeled),
              "bootstrap": {"rounds": rounds, "seed": seed, "unit": "entri", "interval": "persentil 95%"}}
    all_errors = []
    for split in sorted({g["split"] for g in gold.values()}):
        report[split], errors = score(gold, predicted, split)
        in_split = [eid for eid, g in gold.items() if g["split"] == split]
        report[split]["by_corpus"] = {
            name: score({e: gold[e] for e in in_split if corpus_of(e) == name}, predicted, split)[0]
            for name in sorted({corpus_of(e) for e in in_split})}
        report[split]["micro_entity_f1_ci95"] = bootstrap_f1(gold, predicted, in_split, rounds, seed)
        all_errors += [{**e, "split": split, "corpus": corpus_of(e["entry_id"])} for e in errors]
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "scores.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    _write(report_dir / "errors.csv", ["split", "corpus", "entry_id", "type", "error", "name"], all_errors)
    return report


def _num(value) -> str:
    return "–" if value is None else f"{value:.3f}".replace(".", ",")


def bab_tables(scores: dict, agreement_report: dict | None = None, split: str = "test") -> str:
    """Tabel markdown siap tempel ke bab 3.8 dari ``scores.json`` dan ``agreement.json``."""
    part = scores[split]
    names = (("technology", "Technology"), ("skill", "Skill"), ("micro_entity", "Micro-average entitas"))
    ci = part.get("micro_entity_f1_ci95", {})
    lines = [f"| Ukuran (split {split}, n = {part['entries']}) | Precision | Recall | F1 |",
             "| --- | ---: | ---: | ---: |"]
    lines += [f"| {label} | {_num(part[k]['precision'])} | {_num(part[k]['recall'])} | {_num(part[k]['f1'])} |"
              for k, label in names]
    lines += ["", f"Interval bootstrap 95% micro-F1: {_num(ci.get('lower'))}–{_num(ci.get('upper'))}"
                  f" ({ci.get('rounds', '?')} ulangan, seed {ci.get('seed', '?')}, unit entri).", "",
              "| Korpus | Technology F1 | Skill F1 | Micro-F1 |", "| --- | ---: | ---: | ---: |"]
    for name, sub in part.get("by_corpus", {}).items():
        lines.append(f"| {name} (n = {sub['entries']}) | {_num(sub['technology']['f1'])} | "
                     f"{_num(sub['skill']['f1'])} | {_num(sub['micro_entity']['f1'])} |")
    if agreement_report:
        f1 = agreement_report["pairwise_f1"]
        lines += ["", "| Kesepakatan anotator (F1 berpasangan) | Technology | Skill | Peran |",
                  "| --- | ---: | ---: | ---: |",
                  f"| Sebelum adjudikasi | {_num(f1['technology'])} | {_num(f1['skill'])} | {_num(f1['role'])} |"]
    return "\n".join(lines) + "\n"


def validate_annotation(path: Path, knowledge=None, split_path: Path = ANNOTATION_DIR / "split.csv") -> dict:
    """Periksa berkas anotasi sebelum dinilai: kolom, kelengkapan baris, dan nama baku.

    Nama yang tidak ada di kamus dihitung sebagai FN palsu bila lolos, jadi dilaporkan beserta
    saran nama terdekat. Entitas baru ditulis di kolom ``catatan`` sebagai ``BARU: nama``.
    """
    import difflib

    if knowledge is None:
        from rsbp.taxonomy import load_knowledge
        knowledge = load_knowledge()
    valid = {"technology": set(knowledge.technologies), "skill": set(knowledge.skills),
             "role": set(knowledge.roles)}
    rows = _read(path)
    expected = {row["entry_id"] for row in _read(split_path)} if split_path.exists() else set()
    problems, filled, new_entities = [], 0, []
    for row in rows:
        labels = {kind: _labels(row.get(column, "")) for kind, column in LABEL_COLUMNS.items()}
        filled += any(labels.values()) or (row.get("gold_role", "").strip().casefold() == "unknown")
        for kind, names in labels.items():
            for name in sorted(names - valid[kind]):
                guess = difflib.get_close_matches(name, valid[kind], n=1, cutoff=0.6)
                problems.append({"entry_id": row["entry_id"], "kolom": LABEL_COLUMNS[kind], "nama": name,
                                 "saran": guess[0] if guess else ""})
        note = row.get("catatan", "")
        new_entities += [part.split(":", 1)[1].strip() for part in note.split(";")
                         if part.strip().upper().startswith("BARU:")]
    ids = [row["entry_id"] for row in rows]
    return {
        "file": str(path), "rows": len(rows), "rows_filled": filled,
        "missing_entries": sorted(expected - set(ids)), "unexpected_entries": sorted(set(ids) - expected)
        if expected else [], "duplicate_entries": sorted(e for e, c in Counter(ids).items() if c > 1),
        "unknown_names": problems, "new_entities_noted": sorted(set(new_entities)),
        "ok": not problems and (not expected or set(ids) == expected),
    }


def resolve_conflict(kind: str, a: set[str], b: set[str]) -> set[str] | None:
    """Kebijakan pra-isi saat anotator A dan B berbeda. ``None`` = harus didiskusikan.

    Ditetapkan 12 Des 2026: **tidak ada perbedaan yang diputuskan otomatis**, untuk semua jenis label.
    Irisan A∩B akan menurunkan recall gold secara sistematis, gabungan A∪B menaikkan entitas yang hanya
    dilihat satu orang, dan keduanya berarti label gold dibuat tanpa keputusan anotator. Baris yang
    sepakat sudah terisi otomatis; perbedaan diputuskan bersama dengan pedoman anotasi.
    """
    return None


def prepare_adjudication(path_a: Path, path_b: Path, out_path: Path = ANNOTATION_DIR / "anotasi_final_draft.csv") -> dict:
    """Gabungkan A dan B: baris yang sepakat terisi otomatis, yang berbeda diberi tanda DISKUSI."""
    a, b = {r["entry_id"]: r for r in _read(path_a)}, {r["entry_id"]: r for r in _read(path_b)}
    if set(a) != set(b):
        raise ValueError("Berkas A dan B harus berisi entry_id yang sama.")
    rows, pending = [], Counter()
    for entry_id in sorted(a):
        row = {field: a[entry_id].get(field, "") for field in TEMPLATE_FIELDS}
        notes = []
        for kind, column in LABEL_COLUMNS.items():
            left, right = _labels(a[entry_id][column]), _labels(b[entry_id][column])
            decided = left if left == right else resolve_conflict(kind, left, right)
            if decided is None:
                row[column] = ""
                notes.append(f"DISKUSI {column}: A={';'.join(sorted(left)) or '-'} | B={';'.join(sorted(right)) or '-'}")
                pending[kind] += 1
            else:
                row[column] = ";".join(sorted(decided)) or ("Unknown" if kind == "role" else "")
        row["catatan"] = " || ".join(notes + [n for n in (a[entry_id].get("catatan", ""),
                                                          b[entry_id].get("catatan", "")) if n])
        rows.append(row)
    _write(out_path, TEMPLATE_FIELDS, rows)
    return {"output": str(out_path), "entries": len(rows), "need_discussion": dict(pending),
            "entries_need_discussion": sum(1 for r in rows if "DISKUSI" in r["catatan"])}

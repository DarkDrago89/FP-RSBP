"""Anotasi silang lima anggota: setiap entri split dilabeli dua anggota yang berbeda.

Menggantikan skema lama (Andie = A, Maulana = B untuk 100 entri) supaya setiap anggota ikut di
tahap akuisisi label emas. Alat evaluasi tetap memakai anotasi_A.csv dan anotasi_B.csv.

    python scripts\\anotasi_silang.py bagi      # buat 5 lembar (40 entri per anggota) + pembagian_anotasi.csv
    python scripts\\anotasi_silang.py gabung    # gabungkan lembar terisi -> anotasi_A.csv + anotasi_B.csv

Pembagian: 100 entri dibagi ke 5 blok @20 entri, distratifikasi per split (dev/test) x korpus
(primer/tambahan) dengan seed 42, sehingga setiap blok berisi 12 dev + 8 test. Blok k dilabeli
anggota k sebagai anotator A dan anggota k+1 sebagai anotator B (melingkar).
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

ANGGOTA = ["Agil", "Andie", "Pradipta", "Hisyam", "Maulana"]
FIELDS = ["entry_id", "split", "source", "title", "text", "gold_technology", "gold_skill", "gold_role", "catatan"]
ANNOTATION = Path("data/annotation")
OUT_DIR = ANNOTATION / "anotasi_silang"


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _write(path: Path, fields: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def bagi(template_path: Path = ANNOTATION / "anotasi_template.csv", split_path: Path = ANNOTATION / "split.csv",
         out_dir: Path = OUT_DIR, seed: int = 42) -> dict:
    template = _read(template_path)
    corpus = {row["entry_id"]: row["corpus"] for row in _read(split_path)}
    rng = random.Random(seed)
    groups = defaultdict(list)
    for row in sorted(template, key=lambda r: r["entry_id"]):
        groups[(row["split"], corpus[row["entry_id"]])].append(row)
    block_of = {}
    offset = 0
    for key in sorted(groups):  # dibagikan bergiliran agar tiap blok mendapat porsi yang sama per strata
        rows = groups[key]
        rng.shuffle(rows)
        for i, row in enumerate(rows):
            block_of[row["entry_id"]] = (i + offset) % len(ANGGOTA) + 1
        offset += len(rows)
    plan, sheets = [], defaultdict(list)
    for row in template:
        block = block_of[row["entry_id"]]
        annot_a, annot_b = ANGGOTA[block - 1], ANGGOTA[block % len(ANGGOTA)]
        plan.append({"entry_id": row["entry_id"], "split": row["split"], "corpus": corpus[row["entry_id"]],
                     "blok": block, "anotator_A": annot_a, "anotator_B": annot_b})
        for name, role in ((annot_a, "A"), (annot_b, "B")):
            sheets[name].append({**{f: row.get(f, "") for f in FIELDS}, "blok": block, "peran_anotasi": role})
    plan.sort(key=lambda r: (r["blok"], r["entry_id"]))
    _write(out_dir / "pembagian_anotasi.csv", ["entry_id", "split", "corpus", "blok", "anotator_A", "anotator_B"], plan)
    for name in ANGGOTA:
        rows = sorted(sheets[name], key=lambda r: (r["blok"], r["entry_id"]))
        _write(out_dir / f"anotasi_{name}.csv", FIELDS + ["blok", "peran_anotasi"], rows)
    return {"seed": seed, "per_anggota": {n: len(sheets[n]) for n in ANGGOTA},
            "per_blok": {str(b): dict(Counter(r["split"] for r in plan if r["blok"] == b)) for b in range(1, 6)}}


def gabung(sheet_dir: Path = OUT_DIR, out_a: Path = ANNOTATION / "anotasi_A.csv",
           out_b: Path = ANNOTATION / "anotasi_B.csv") -> dict:
    """Satukan lembar anggota. Gagal bila ada entri yang hilang, ganda, atau dilabeli orang yang sama dua kali."""
    plan = {row["entry_id"]: row for row in _read(sheet_dir / "pembagian_anotasi.csv")}
    found = {"A": {}, "B": {}}
    for name in ANGGOTA:
        for row in _read(sheet_dir / f"anotasi_{name}.csv"):
            role, entry = row["peran_anotasi"], row["entry_id"]
            expected = plan.get(entry, {}).get(f"anotator_{role}")
            if expected != name:
                raise ValueError(f"{entry} peran {role} seharusnya dilabeli {expected}, bukan {name}.")
            if entry in found[role]:
                raise ValueError(f"{entry} muncul dua kali sebagai anotator {role}.")
            found[role][entry] = row
    for role in ("A", "B"):
        missing = sorted(set(plan) - set(found[role]))
        if missing:
            raise ValueError(f"Anotator {role} belum lengkap: {len(missing)} entri hilang, mis. {missing[:3]}.")
    order = sorted(plan)
    _write(out_a, FIELDS, [found["A"][e] for e in order])
    _write(out_b, FIELDS, [found["B"][e] for e in order])
    return {"entries": len(order), "output": [str(out_a), str(out_b)]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("perintah", choices=["bagi", "gabung"])
    parser.add_argument("--force", action="store_true", help="Timpa lembar yang sudah ada (bagi)")
    args = parser.parse_args()
    if args.perintah == "bagi":
        if (OUT_DIR / "pembagian_anotasi.csv").exists() and not args.force:
            raise SystemExit(f"{OUT_DIR} sudah ada; lembar yang mungkin sudah diisi tidak ditimpa tanpa --force.")
        result = bagi()
    else:
        result = gabung()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Rekap lembar kewajaran yang sudah diisi penilai berlatar TI (proposal 3.8).

    python scripts\\rekap_kewajaran.py data\\annotation\\kewajaran_penilai1.csv [penilai2.csv ...]
Menghitung berapa butir yang dinilai wajar per jenis (entitas/komunitas) untuk tiap penilai,
rata-rata skor 1-5, dan (bila ada 2 penilai atau lebih) persentase butir yang semua penilainya sepakat.
Butir yang belum dinilai tidak dihitung; skrip tidak pernah mengisi penilaian.
"""
import csv
import sys
from collections import defaultdict


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def main(paths):
    verdicts = defaultdict(dict)
    for path in paths:
        rows = read(path)
        by_type = defaultdict(lambda: {"wajar": 0, "dinilai": 0, "skor": []})
        for row in rows:
            verdict = row["wajar (y/t/ragu)"].strip().lower()
            if verdict not in ("y", "t", "ragu"):
                continue
            stats = by_type[row["jenis"]]
            stats["dinilai"] += 1
            stats["wajar"] += verdict == "y"
            if row["skor 1-5"].strip():
                stats["skor"].append(float(row["skor 1-5"].replace(",", ".")))
            verdicts[row["no"]][path] = verdict
        print(f"== {path}")
        for kind, s in by_type.items():
            mean = sum(s["skor"]) / len(s["skor"]) if s["skor"] else float("nan")
            print(f"   {kind:10} wajar {s['wajar']}/{s['dinilai']}  rata-rata skor {mean:.2f}")
    if len(paths) > 1:
        complete = [v for v in verdicts.values() if len(v) == len(paths)]
        agree = sum(len(set(v.values())) == 1 for v in complete)
        print(f"Kesepakatan antarpenilai: {agree}/{len(complete)} butir sama persis")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1:])

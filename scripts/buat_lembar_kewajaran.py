"""Bangun ulang lembar kewajaran (proposal 3.8) dari keluaran `rsbp network` terbaru.

    python scripts\\buat_lembar_kewajaran.py [--network reports\\network] [--out data\\annotation\\kewajaran_isian.csv]

Butir: 10 entitas PageRank teratas graf gabungan dan setiap komunitas berukuran >= MIN_COMMUNITY.
Keterangan hanya berisi fakta (label, jumlah entri, domain dominan, anggota teratas) agar tidak
mengarahkan penilai. Kolom penilaian selalu dikosongkan; skrip ini tidak pernah mengisi penilaian.
Jangan jalankan ulang setelah lembar dikirim ke penilai, karena nomor butir bisa bergeser.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

MIN_COMMUNITY = 3        # komunitas 1-2 simpul (simpul terpencil) tidak bermakna untuk dinilai
TOP_MEMBERS = 12
FIELDS = ["no", "jenis", "item", "keterangan", "wajar (y/t/ragu)", "skor 1-5", "komentar"]


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def build(network: Path) -> tuple[list[dict], dict]:
    top = sorted((r for r in read(network / "top10_gabungan.csv") if r["metric"] == "pagerank"),
                 key=lambda r: int(r["rank"]))
    communities = read(network / "communities_gabungan.csv")
    kept = [c for c in communities if int(c["size"]) >= MIN_COMMUNITY]
    rows = []
    for r in top:
        rows.append({"jenis": "entitas", "item": f"#{r['rank']} PageRank: {r['name']}",
                     "keterangan": f"{r['label']}; muncul di {r['frequency']} entri"})
    for c in sorted(kept, key=lambda c: int(c["community"])):
        members = "; ".join(c["top_members"].split("; ")[:TOP_MEMBERS])
        rows.append({"jenis": "komunitas", "item": f"Komunitas {c['community']} ({c['size']} simpul)",
                     "keterangan": f"Domain dominan: {c['dominant_domains']}. Anggota teratas: {members}"})
    for i, row in enumerate(rows, 1):
        row.update({"no": i, "wajar (y/t/ragu)": "", "skor 1-5": "", "komentar": ""})
    info = {"entitas": len(top), "komunitas": len(kept),
            "komunitas_dilewati": [f"{c['community']} ({c['size']} simpul)" for c in communities if c not in kept]}
    return rows, info


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--network", type=Path, default=Path("reports/network"))
    parser.add_argument("--out", type=Path, default=Path("data/annotation/kewajaran_isian.csv"))
    args = parser.parse_args()
    rows, info = build(args.network)
    with args.out.open("w", encoding="utf-8-sig", newline="") as stream:   # BOM: dibuka rapi di Excel
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} butir ({info['entitas']} entitas, {info['komunitas']} komunitas) -> {args.out}")
    if info["komunitas_dilewati"]:
        print("komunitas dilewati (< %d simpul): %s" % (MIN_COMMUNITY, ", ".join(info["komunitas_dilewati"])))


if __name__ == "__main__":
    main()

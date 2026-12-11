"""Perubahan kamus Skill hasil tinjauan Andie, 11 Des 2026 (data di luar split test saja).

Dijalankan sekali; idempoten (skill/alias yang sudah ada tidak digandakan).
    python scripts\\perubahan_kamus_skill.py
Sumber bukti: tag yang masih tak terpetakan sesudah kamus Technology Agil diperluas
(FP/reports/review/kandidat_tag_tak_terpetakan.csv) dan catatan serah-terima Agil untuk Andie.
"""

import csv
from pathlib import Path

PATH = Path("resource/dictionaries/skill.csv")

# Skill baru: nama -> (domain, alias Indonesia, alias Inggris). Semuanya kemampuan, bukan alat bernama.
NEW = {
    "Rekayasa Data": ("Data Engineering", "rekayasa data;arsitektur data",
                      "data engineering;data architecture"),
    "Basis Data Relasional": ("Database", "basis data relasional;database relasional",
                              "relational database;relational databases;rdbms;relational database management system"),
    "Basis Data NoSQL": ("Database", "basis data non-relasional;database non-relasional;database nosql",
                         "nosql;nosql database;nosql databases;non-relational database;non-relational databases"),
    # "algorithms"/"algoritma" saja TIDAK dipakai: di konteks ML artinya algoritma model, bukan
    # kemampuan struktur data. "data structure"/"struktur data" tunggal sering berarti skema data.
    "Struktur Data dan Algoritma": ("Software Development", "algoritma dan struktur data;struktur data dan algoritma",
                                    "data structures;data structures and algorithms;algorithms and data structures"),
    "Pola Arsitektur MVC/MVVM": ("Software Development", "pola mvc;konsep mvc",
                                 "mvc;model-view-controller;model view controller;mvvm;model-view-viewmodel"),
    "Praktik DevOps": ("DevOps", "praktik devops;budaya devops", "devops;devops practices;devops culture"),
    "Internet of Things": ("Networking & System Administration", "perangkat iot;internet untuk segala",
                           "internet of things;iot"),
    "Optimasi Mesin Pencari": ("Frontend", "optimasi mesin pencari",
                               "search engine optimization;search engine optimisation;seo"),
    "Pengolahan Spreadsheet": ("Data Analytics", "lembar kerja;olah data spreadsheet",
                               "spreadsheet;spreadsheets;spreadsheet skills"),
}

# Alias tambahan untuk skill lama: nama -> (alias Indonesia, alias Inggris).
ADD_ALIASES = {
    "Manajemen Basis Data": ("pengelolaan data", "databases;database systems;data management"),
    "Perancangan Basis Data": ("", "database development;data models;data model"),
    "Data Warehousing": ("", "olap;data cube;data cubes"),
    "Pengembangan Perangkat Lunak": ("pengembangan sistem;membangun sistem;mengembangkan sistem",
                                     "system development;systems development"),
    "Pemodelan Sistem": ("", "systems design"),
    "Arsitektur Perangkat Lunak": ("sistem terdistribusi", "distributed systems;distributed system"),
    "Analisis Kebutuhan": ("", "product requirements;customer requirements;client requirements;technical requirements"),
    "Troubleshooting": ("akar masalah", "root cause"),
    "Monitoring Sistem": ("", "site reliability engineering"),
    "Perancangan UI/UX": ("desain web;desain website", "web design"),
    "Entri dan Administrasi Data": ("pengumpulan data", "data collection"),
    "Komunikasi": ("mendengarkan aktif", "active listening"),
    "Kerja Sama Tim": ("", "coordination skills"),
}

# Sengaja TIDAK ditambahkan (dicatat di tinjauan): Computer Science, Computer Engineering,
# Information Technology, Informatics (bidang pendidikan, bukan skill); Extract/Transform (pecahan
# tag "Extract, Transform, Load (ETL)" yang sudah terpetakan lewat "etl"); Functionality, Stack,
# Reliability, Administration, Automation, Optimization (terlalu generik); Query Writing (milik
# kamus Technology/SQL).


def _merge(current: str, extra: str) -> str:
    items = [a for a in current.split(";") if a]
    return ";".join(items + [a for a in extra.split(";") if a and a not in items])


def main() -> None:
    with PATH.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    fields = list(rows[0])
    by_name = {row["name"]: row for row in rows}
    for name, (alias_id, alias_en) in ADD_ALIASES.items():
        row = by_name[name]
        row["aliases_id"] = _merge(row["aliases_id"], alias_id)
        row["aliases_en"] = _merge(row["aliases_en"], alias_en)
    added = 0
    for name, (domain, alias_id, alias_en) in NEW.items():
        if name not in by_name:
            rows.append({"name": name, "domain": domain, "aliases_id": alias_id, "aliases_en": alias_en})
            added += 1
    with PATH.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"skill baru: {added}; total: {len(rows)}; skill dengan alias tambahan: {len(ADD_ALIASES)}")


if __name__ == "__main__":
    main()

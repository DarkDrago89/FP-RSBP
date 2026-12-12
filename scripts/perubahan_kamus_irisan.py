"""Perubahan kamus hasil tinjauan evidence per irisan, 12 Des 2026 (entri non-test saja).

Setiap blok dipisah menurut domain pemiliknya (pembagian v2). Dasar keputusan, termasuk jumlah
kemunculan dan contoh konteks setiap alias, ada di docs/review/tinjauan-evidence-irisan.md.
Idempoten: menjalankan ulang tidak menggandakan alias, entri, atau pola.
    .venv\\Scripts\\python.exe scripts\\perubahan_kamus_irisan.py
"""

import csv
from pathlib import Path

DICT = Path("resource/dictionaries")

# ---- Teknologi: nama -> (kategori, alias) --------------------------------------------------
NEW_TECH = {
    # Agil (Office Tool)
    "Microsoft Visio": ("Office Tool", "visio;microsoft visio;ms visio"),
    # Pradipta (Machine Learning & AI, Data Engineering)
    "Amazon SageMaker": ("ML Library", "sagemaker;amazon sagemaker;aws sagemaker"),
    "Vertex AI": ("ML Library", "vertex ai;google vertex ai"),
    "Amazon EMR": ("Big Data & Pipeline Tool", "amazon emr;aws emr"),
    "AWS Glue": ("Big Data & Pipeline Tool", "aws glue"),
    "Cloudera": ("Big Data & Pipeline Tool", "cloudera"),
    # Hisyam (DevOps). "antivirus" sudah menjadi alias skill Keamanan Informasi, jadi tidak ditambah.
    "SourceTree": ("Version Control", "sourcetree"),
}
ADD_TECH_ALIASES = {
    "SPSS": "spps",                        # Agil: typo berulang "sas/spps"
    "Google Analytics": "ga4;google analytics 4",   # Agil
    # Hisyam: menyerap "amazon web service" agar tidak terbaca Perancangan API (temuan Andie)
    "AWS": "amazon web service",
}

# ---- Skill: nama -> (domain, alias_id, alias_en) ------------------------------------------
NEW_SKILL = {
    # Maulana (Enterprise Systems): CRM bukan ERP, sebelumnya alias "crm" dipetakan ke Sistem ERP
    "Sistem CRM": ("Enterprise Systems", "sistem crm",
                   "crm;crm system;customer relationship management;crm integration"),
}
REMOVE_SKILL_ALIASES = {
    "Analisis Data": {"data-driven", "data driven"},      # Agil: umumnya budaya perusahaan
    "Sistem ERP": {"crm", "crm system"},                   # Maulana: pindah ke Sistem CRM
    "Optimasi Performa Aplikasi": {"scalable"},            # Maulana: kata sifat produk
}

# ---- JobRole (Pradipta, R5): nama -> pola judul tambahan -----------------------------------
ADD_ROLE_PATTERNS = {
    "Data Analyst": "data analist;statistician",
    "Data Engineer": "data architect;data architecture",
    "Data Scientist": "data sciene",
    "Software Engineer": "software architect",
    "IT Consultant": "solutions architect",
    "Network & System Administrator": "data center",
}


def _items(value: str) -> list[str]:
    return [a for a in value.split(";") if a]


def _merge(current: str, extra: str) -> str:
    items = _items(current)
    return ";".join(items + [a for a in _items(extra) if a not in items])


def _load(name: str):
    with (DICT / name).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    return rows, list(rows[0])


def _save(name: str, fields: list[str], rows: list[dict]) -> None:
    with (DICT / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    rows, fields = _load("technology.csv")
    by_name = {r["name"]: r for r in rows}
    for name, extra in ADD_TECH_ALIASES.items():
        by_name[name]["aliases"] = _merge(by_name[name]["aliases"], extra)
    new_tech = [n for n in NEW_TECH if n not in by_name]
    rows += [{"name": n, "category": NEW_TECH[n][0], "aliases": NEW_TECH[n][1], "short_aliases": ""}
             for n in new_tech]
    _save("technology.csv", fields, rows)
    tech_total = len(rows)

    rows, fields = _load("skill.csv")
    by_name = {r["name"]: r for r in rows}
    for name, removed in REMOVE_SKILL_ALIASES.items():
        for column in ("aliases_id", "aliases_en"):
            by_name[name][column] = ";".join(a for a in _items(by_name[name][column]) if a not in removed)
    new_skill = [n for n in NEW_SKILL if n not in by_name]
    rows += [{"name": n, "domain": NEW_SKILL[n][0], "aliases_id": NEW_SKILL[n][1], "aliases_en": NEW_SKILL[n][2]}
             for n in new_skill]
    _save("skill.csv", fields, rows)
    skill_total = len(rows)

    rows, fields = _load("jobrole.csv")
    by_name = {r["name"]: r for r in rows}
    for name, extra in ADD_ROLE_PATTERNS.items():
        by_name[name]["title_patterns"] = _merge(by_name[name]["title_patterns"], extra)
    _save("jobrole.csv", fields, rows)

    print(f"teknologi baru: {len(new_tech)} (total {tech_total}); skill baru: {len(new_skill)} "
          f"(total {skill_total}); peran dengan pola tambahan: {len(ADD_ROLE_PATTERNS)}")


if __name__ == "__main__":
    main()

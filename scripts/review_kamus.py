"""Tinjauan kamus Technology (bagian Agil) tanpa melihat split test.

1. Celah recall: tag pada entri daftar-tag (Glints/LinkedIn/Techinasia) yang tidak memuat alias apa pun.
2. Presisi: contoh konteks untuk alias Technology yang bermakna ganda.

Pakai dari root:  .venv\\Scripts\\python.exe scripts\\review_kamus.py
Keluaran: reports/review/kandidat_tag_tak_terpetakan.csv, reports/review/konteks_alias_ambigu.csv
"""

from __future__ import annotations

import ast
import csv
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

from rsbp.extract import Extractor
from rsbp.taxonomy import load_knowledge

AMBIGUOUS = ["spring", "swift", "sketch", "slack", "spark", "hive", "elk", "lan", "wan", "sas", "sap",
             "oracle", "rails", "gin", "apache", "windows", "bootstrap", "jest", "cucumber", "looker",
             "canva", "rust", "ruby", "dart", "scala", "excel", "react", "vue", "ionic", "mongo", "redis",
             "tableau", "spreadsheet", "spreadsheets", "json", "xml", "dbt", "gpt", "flask", "express js"]


def read(path: str) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def split_tags(entry: dict) -> list[str]:
    text = entry["text"]
    if entry["source"] == "glints":
        return [t.strip() for t in ast.literal_eval(text)]
    if entry["source"] == "webdev_linkedin":
        return [t.strip() for t in re.split(r",\s*|\s+and\s+", text) if t.strip()]
    return []  # Techinasia/workbook-Glints tidak berpembatas; dicek per entri saja


def main() -> None:
    test = {r["entry_id"] for r in read("data/annotation/split.csv") if r["split"] == "test"}
    entries = [e for e in read("data/processed/entries.csv") if e["in_scope"] == "1" and e["entry_id"] not in test]
    extractor = Extractor(load_knowledge())

    unmatched, sources = Counter(), defaultdict(set)
    for entry in entries:
        if entry["unit"] != "skill_tags":
            continue
        for tag in split_tags(entry):
            if tag and not extractor.mentions(tag):
                unmatched[tag] += 1
                sources[tag].add(entry["source"])
    out = Path("reports/review")
    out.mkdir(parents=True, exist_ok=True)
    with (out / "kandidat_tag_tak_terpetakan.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["tag", "jumlah_entri", "sumber"])
        for tag, count in unmatched.most_common():
            writer.writerow([tag, count, ";".join(sorted(sources[tag]))])

    rng = random.Random(42)
    contexts = defaultdict(list)
    for entry in entries:
        for mention in extractor.mentions(entry["text"]):
            alias = " ".join(mention.alias.casefold().split())
            if mention.label == "Technology" and alias in AMBIGUOUS:
                start = max(0, mention.start - 45)
                contexts[alias].append((entry["entry_id"], mention.name,
                                        entry["text"][start:mention.end + 45].replace("\n", " ")))
    with (out / "konteks_alias_ambigu.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["alias", "jumlah", "entry_id", "technology", "konteks", "benar(y/n)"])
        for alias in sorted(contexts):
            sample = rng.sample(contexts[alias], min(6, len(contexts[alias])))
            for entry_id, name, context in sample:
                writer.writerow([alias, len(contexts[alias]), entry_id, name, context, ""])
    print(f"tag tak terpetakan: {len(unmatched)} unik; alias ambigu dicek: {len(contexts)}")


if __name__ == "__main__":
    main()

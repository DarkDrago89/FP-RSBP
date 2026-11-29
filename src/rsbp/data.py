"""Audit CSV kalimat penerbit tanpa mengubah data mentah."""

import csv
import hashlib
import io
from collections import Counter
from pathlib import Path


def audit_sentences(path: Path) -> dict:
    raw = path.read_bytes()
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    expected = {"sent_id", "posting_id_inferred", "text", "flag"}
    if len(reader.fieldnames or []) != 4 or set(reader.fieldnames) != expected:
        raise ValueError("CSV harus memiliki kolom sent_id, posting_id_inferred, text, flag.")

    ids, postings, texts = set(), set(), set()
    flags = Counter()
    rows = flagged_rows = under_six_tokens = 0
    for row in reader:
        if None in row or any(value is None for value in row.values()):
            raise ValueError(f"Jumlah field tidak sesuai pada baris CSV {reader.line_num}.")
        for column in ("sent_id", "posting_id_inferred", "text"):
            if not row[column].strip():
                raise ValueError(f"{column} kosong pada baris CSV {reader.line_num}.")
        sentence_id = row["sent_id"]
        if sentence_id != sentence_id.strip() or sentence_id in ids:
            raise ValueError(f"sent_id berulang atau memiliki spasi tepi: {sentence_id!r}.")
        ids.add(sentence_id)
        postings.add(row["posting_id_inferred"])
        texts.add(row["text"])
        row_flags = {flag.strip() for flag in row["flag"].split(";") if flag.strip()}
        flags.update(row_flags)
        rows += 1
        flagged_rows += bool(row_flags)
        under_six_tokens += len(row["text"].split()) < 6

    if not rows:
        raise ValueError("CSV tidak berisi kalimat.")
    return {
        "source": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "unit": "sentence",
        "rows": rows,
        "unique_sentence_ids": len(ids),
        "inferred_posting_groups": len(postings),
        "duplicate_text_rows": rows - len(texts),
        "flagged_rows": flagged_rows,
        "flag_counts": dict(sorted(flags.items())),
        "sentences_under_six_whitespace_tokens": under_six_tokens,
        "role_title_available": False,
    }

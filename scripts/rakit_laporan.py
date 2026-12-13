"""Rakit semua draf bab di docs/laporan menjadi satu berkas Markdown untuk penyuntingan akhir.

    python scripts\\rakit_laporan.py   # -> docs\\laporan\\laporan-lengkap.md

Urutan: 3.2-3.3 (pengumpulan, pra-pemrosesan, kamus), 3.4 (skema), 3.8 (evaluasi), 4.x (hasil
analisis jaringan), lalu subbab irisan kelima anggota. Isi bab tidak diubah; judul tingkat satu
diturunkan satu tingkat supaya daftar isi rapi. Jalankan ulang setiap kali sebuah bab berubah.
"""

from __future__ import annotations

import re
from pathlib import Path

LAPORAN = Path("docs/laporan")
OUTPUT = LAPORAN / "laporan-lengkap.md"
MEMBERS = ["agil", "andie", "pradipta", "hisyam", "maulana"]


def _demote(text: str) -> str:
    """Turunkan setiap judul satu tingkat (# -> ##), kecuali di dalam blok kode."""
    out, in_code = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        out.append("#" + line if not in_code and re.match(r"#{1,5} ", line) else line)
    return "\n".join(out).strip() + "\n"


def _split_evaluation(text: str) -> tuple[str, str]:
    marker = "## 3.8 "
    i = text.index(marker)
    return text[:i], text[i:]


def build(out_path: Path = OUTPUT) -> dict:
    praproses, evaluasi = _split_evaluation((LAPORAN / "bab-praproses-evaluasi.md").read_text(encoding="utf-8"))
    praproses = praproses.replace("Data, dan Evaluasi", "Data, dan Kamus", 1)  # 3.8 dipindah ke bagian sendiri
    parts = [("Pengumpulan, pra-pemrosesan data, dan kamus", praproses),
             ("Skema semantic network", (LAPORAN / "bab-skema.md").read_text(encoding="utf-8")),
             ("Rancangan dan hasil evaluasi ekstraksi", evaluasi),
             ("Hasil analisis jaringan", (LAPORAN / "bab-hasil-analisis-jaringan.md").read_text(encoding="utf-8"))]
    parts += [(f"Irisan {name.capitalize()}", (LAPORAN / f"bab-irisan-{name}.md").read_text(encoding="utf-8"))
              for name in MEMBERS]
    lines = ["# Laporan FP-RSBP: Semantic Network Kebutuhan Skill Lowongan Kerja IT", "",
             "Dirakit dari draf bab di `docs/laporan/` dengan `scripts/rakit_laporan.py`. Sunting draf babnya,",
             "lalu rakit ulang; jangan menyunting berkas ini langsung.", "", "## Daftar isi", ""]
    lines += [f"{i}. {title}" for i, (title, _) in enumerate(parts, 1)]
    body = []
    for title, text in parts:
        text = _demote(text)
        if not text.startswith("## "):  # bagian 3.8 tidak punya judul bab sendiri
            text = f"## {title}\n\n" + text
        body.append(re.sub(r"^## Draf (?:Bab — |subbab )", "## ", text, count=1, flags=re.M).replace(
            "## irisan", "## Irisan", 1))
    out_path.write_text("\n".join(lines) + "\n\n" + "\n---\n\n".join(body), encoding="utf-8")
    return {"output": str(out_path), "bagian": len(parts), "baris": sum(t.count("\n") for t in body)}


if __name__ == "__main__":
    import json
    print(json.dumps(build(), ensure_ascii=False, indent=2))

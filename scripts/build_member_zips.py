"""Buat paket zip pembagian tugas FP-RSBP ke dist/pembagian/.

Pakai dari root repo:
    .venv\\Scripts\\python.exe scripts\\build_member_zips.py [--verify]

Setiap zip anggota berisi berkas MILIK anggota, berkas PENDUKUNG yang dibutuhkan untuk menjalankan
tahapnya, berkas bersama (CLI, konfigurasi, dokumen proyek), serta TUGAS-<Nama>.md di root.
``--verify`` mengekstrak setiap zip ke folder sementara lalu menjalankan tes dan perintah tahap
anggota tersebut memakai kode di dalam zip (bukan kode repo).
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "pembagian"
EXCLUDE_PARTS = {".git", ".venv", "__pycache__", "dist", ".pytest_cache", ".claude"}
EXCLUDE_NAMES = {".env"}

COMMON = [
    "README.md", "AGENTS.md", "pyproject.toml", "requirements.lock.txt", ".gitignore", ".gitattributes",
    "docs/pembagian-tugas.md", "docs/Proposal FP RSBP.docx.pdf", "docs/plans/*.md",
    "docs/analysis/dataset-review.md", ".agents/skills/*/SKILL.md",
    "src/rsbp/__init__.py", "src/rsbp/__main__.py", "src/rsbp/data.py",
    "scripts/run_pipeline.ps1", "tests/test_cli.py", "tests/test_data.py",
]

MEMBERS = [
    {
        "no": 1, "name": "Agil", "topic": "Praproses-KamusTechnology-Evaluasi", "tugas": "docs/tugas/1-agil.md",
        "own": ["src/rsbp/text.py", "src/rsbp/preprocess.py", "src/rsbp/evaluate.py",
                "resource/dictionaries/technology.csv", "resource/*.csv", "resource/*.xlsx",
                "resource/mendeley/**/*", "data/annotation/split.csv", "data/annotation/anotasi_template.csv",
                "data/annotation/kasus_sulit_template.csv", "docs/evaluasi/pedoman-anotasi.md",
                "docs/analysis/*.json", "tests/test_text_preprocess.py", "tests/test_evaluate.py",
                "data/processed/entries.csv", "data/processed/postings.csv", "reports/preprocess/*"],
        "support": ["src/rsbp/taxonomy.py", "src/rsbp/extract.py", "resource/dictionaries/domain.csv",
                    "resource/dictionaries/skill.csv", "resource/dictionaries/jobrole.csv",
                    "data/processed/entry_predictions.csv", "reports/extraction/unmapped_terms.json"],
        "commands": [["audit"], ["preprocess"], ["check-taxonomy"]],
    },
    {
        "no": 2, "name": "Andie", "topic": "KamusSkill-Domain-Taksonomi", "tugas": "docs/tugas/2-andie.md",
        "own": ["src/rsbp/taxonomy.py", "resource/dictionaries/domain.csv", "resource/dictionaries/skill.csv",
                "tests/test_taxonomy.py"],
        "support": ["resource/dictionaries/technology.csv", "resource/dictionaries/jobrole.csv",
                    "reports/extraction/unmapped_terms.json", "docs/evaluasi/pedoman-anotasi.md",
                    "data/annotation/anotasi_template.csv"],
        "commands": [["check-taxonomy"]],
    },
    {
        "no": 3, "name": "Pradipta", "topic": "Ekstraksi-JobRole-Cooccurrence", "tugas": "docs/tugas/3-pradipta.md",
        "own": ["src/rsbp/extract.py", "resource/dictionaries/jobrole.csv", "tests/test_extract.py",
                "data/processed/evidence.csv", "data/processed/entry_predictions.csv",
                "data/processed/nodes.csv", "data/processed/edges.csv", "reports/extraction/*"],
        "support": ["src/rsbp/text.py", "src/rsbp/taxonomy.py", "resource/dictionaries/domain.csv",
                    "resource/dictionaries/skill.csv", "resource/dictionaries/technology.csv",
                    "data/processed/entries.csv", "data/annotation/split.csv"],
        "commands": [["check-taxonomy"], ["extract"]],
    },
    {
        "no": 4, "name": "Hisyam", "topic": "Neo4j-Import-Inferensi", "tugas": "docs/tugas/4-hisyam.md",
        "own": ["src/rsbp/graphdb.py", "src/rsbp/inference.py", "cypher/00-schema.cypher",
                "cypher/01-inspect.cypher", "cypher/10-inferensi.cypher", "cypher/20-integritas.cypher",
                "compose.yaml", ".env.example", "data/annotation/kueri_uji_inferensi.csv",
                "tests/test_graphdb_inference.py", "reports/neo4j/*", "reports/inference/*"],
        "support": ["data/processed/nodes.csv", "data/processed/edges.csv", "docs/setup-verification.md"],
        "commands": [["integrity", "--offline"], ["infer", "--offline"]],
    },
    {
        "no": 5, "name": "Maulana", "topic": "Analisis-Jaringan", "tugas": "docs/tugas/5-maulana.md",
        "own": ["src/rsbp/network.py", "cypher/40-visualisasi.cypher", "tests/test_network.py",
                "reports/network/*", "reports/figures/*", "data/processed/network_metrics.csv"],
        "support": ["data/processed/evidence.csv", "data/processed/edges.csv", "data/processed/nodes.csv",
                    "src/rsbp/taxonomy.py", "src/rsbp/graphdb.py", "resource/dictionaries/*.csv",
                    "compose.yaml", ".env.example", "cypher/00-schema.cypher",
                    "docs/evaluasi/pedoman-anotasi.md", "data/annotation/anotasi_template.csv"],
        "commands": [["network"]],
    },
]


def _allowed(path: Path) -> bool:
    rel = path.relative_to(ROOT)
    return path.is_file() and not (set(rel.parts) & EXCLUDE_PARTS) and rel.name not in EXCLUDE_NAMES \
        and not rel.name.endswith((".pyc", ".egg-info")) and ".egg-info" not in str(rel)


def expand(patterns: list[str]) -> list[str]:
    files = []
    for pattern in patterns:
        matches = sorted(p for p in ROOT.glob(pattern) if _allowed(p))
        if not matches:
            raise SystemExit(f"Pola tidak menemukan berkas: {pattern} (jalankan pipeline dulu?)")
        files += [p.relative_to(ROOT).as_posix() for p in matches]
    return list(dict.fromkeys(files))


def manifest(member: dict, own: list[str], support: list[str], common: list[str]) -> str:
    lines = [f"# Isi paket {member['no']}-{member['name']}", "",
             "Ekstrak lalu jalankan dari folder ini (lihat TUGAS dan README):", "",
             "```powershell", "py -3.10 -m venv .venv",
             ".\\.venv\\Scripts\\python.exe -m pip install -r requirements.lock.txt",
             ".\\.venv\\Scripts\\python.exe -m pip install --no-deps -e .",
             ".\\.venv\\Scripts\\python.exe -m unittest discover -s tests -v", "```", "",
             "## MILIK kamu (dikerjakan/dipertanggungjawabkan)", ""]
    lines += [f"- `{f}`" for f in own]
    lines += ["", "## PENDUKUNG (milik anggota lain; jangan diubah tanpa koordinasi)", ""]
    lines += [f"- `{f}`" for f in support]
    lines += ["", "## BERSAMA", ""] + [f"- `{f}`" for f in common]
    return "\n".join(lines) + "\n"


def build() -> list[Path]:
    OUT.mkdir(parents=True, exist_ok=True)
    common = expand(COMMON)
    built = []
    for member in MEMBERS:
        own = expand(member["own"])
        support = [f for f in expand(member["support"]) if f not in own]
        shared = [f for f in common if f not in own and f not in support]
        folder = f"FP-RSBP-{member['name']}"
        target = OUT / f"{member['no']}-{member['name']}-{member['topic']}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for rel in own + support + shared:
                archive.write(ROOT / rel, f"{folder}/{rel}")
            archive.write(ROOT / member["tugas"], f"{folder}/TUGAS-{member['name']}.md")
            archive.writestr(f"{folder}/ISI-PAKET.md", manifest(member, own, support, shared))
        built.append(target)

    full = OUT / "0-FP-RSBP-lengkap.zip"
    with zipfile.ZipFile(full, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(ROOT.rglob("*")):
            if _allowed(path):
                archive.write(path, f"FP-RSBP/{path.relative_to(ROOT).as_posix()}")
    built.insert(0, full)
    return built


def verify(zips: list[Path]) -> bool:
    ok = True
    by_name = {f"{m['no']}-{m['name']}": m for m in MEMBERS}
    for target in zips:
        key = "-".join(target.stem.split("-")[:2])
        member = by_name.get(key)
        with tempfile.TemporaryDirectory() as directory:
            with zipfile.ZipFile(target) as archive:
                archive.extractall(directory)
            root = next(Path(directory).iterdir())
            env = {**os.environ, "PYTHONPATH": str(root / "src"), "PYTHONIOENCODING": "utf-8"}
            env.pop("NEO4J_PASSWORD", None)
            probe = subprocess.run([sys.executable, "-c", "import rsbp, sys; print(rsbp.__file__)"],
                                   cwd=root, env=env, capture_output=True, text=True)
            uses_zip = str(root) in probe.stdout
            tests = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                                   cwd=root, env=env, capture_output=True, text=True)
            summary = tests.stderr.strip().splitlines()[-1] if tests.stderr.strip() else "?"
            count = next((l for l in tests.stderr.splitlines() if l.startswith("Ran ")), "Ran ?")
            results = [f"{count}: {summary}", f"kode dari zip: {uses_zip}"]
            passed = tests.returncode == 0 and uses_zip
            for command in (member or {}).get("commands", []):
                run = subprocess.run([sys.executable, "-m", "rsbp", *command], cwd=root, env=env,
                                     capture_output=True, text=True)
                results.append(f"rsbp {' '.join(command)} -> exit {run.returncode}")
                passed &= run.returncode == 0
            print(f"[{'OK' if passed else 'GAGAL'}] {target.name}: " + " | ".join(results))
            ok &= passed
    return ok


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Uji setiap zip secara terpisah")
    args = parser.parse_args()
    zips = build()
    for target in zips:
        print(f"{target.relative_to(ROOT)}  {target.stat().st_size / 1024:,.0f} KB")
    if args.verify:
        return 0 if verify(zips) else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

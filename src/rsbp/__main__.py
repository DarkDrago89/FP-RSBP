import argparse
import csv
import json
import os
import sys
from pathlib import Path

from rsbp.data import audit_sentences

# Perintah dikelompokkan per anggota; modul diimpor saat perintah dipakai (lazy) sehingga
# paket kerja tiap anggota tetap dapat dijalankan tanpa modul anggota lain.
OWNERS = {
    "audit": "Agil", "preprocess": "Agil", "eval-split": "Agil", "eval-score": "Agil",
    "eval-agreement": "Agil", "eval-validate": "Agil", "eval-adjudicate": "Agil", "eval-tables": "Agil",
    "check-taxonomy": "Andie", "extract": "Pradipta",
    "unmapped": "Pradipta", "check-db": "Hisyam", "import": "Hisyam", "integrity": "Hisyam",
    "infer": "Hisyam", "network": "Maulana", "explain": "semua anggota (explanation & justification)",
}


def check_database() -> dict:
    from neo4j import GraphDatabase

    password = os.environ.get("NEO4J_PASSWORD")
    if not password:
        raise ValueError("Isi environment NEO4J_PASSWORD sebelum memeriksa database.")
    database = os.environ.get("NEO4J_DATABASE", "neo4j")
    with GraphDatabase.driver(
        os.environ.get("NEO4J_URI", "bolt://localhost:7687"),
        auth=(os.environ.get("NEO4J_USER", "neo4j"), password),
        connection_timeout=5,
    ) as driver:
        driver.verify_connectivity()
        with driver.session(database=database) as session:
            result = session.run("RETURN 1 AS ok").single(strict=True)
            if result["ok"] != 1:
                raise ValueError("Database tidak mengembalikan hasil pemeriksaan yang benar.")
    return {"connected": True, "database": database}


def _import(args):
    from rsbp.graphdb import import_graph, open_driver, write_report

    with open_driver() as driver:
        first = import_graph(driver, args.nodes, args.edges)
        result = {"import": first}
        if args.twice:
            second = import_graph(driver, args.nodes, args.edges)
            keys = ("nodes", "edges", "co_occurs_weight_sum", "requires_skill_frequency_sum")
            result["reimport"] = second
            result["idempotent"] = all(first[k] == second[k] for k in keys)
    write_report("import", result)
    return result


def _integrity(args):
    from rsbp.graphdb import check_graph_csv, integrity_checks, load_graph_csv, open_driver, write_report

    nodes, edges, _ = load_graph_csv(args.nodes, args.edges)
    result = {"csv": check_graph_csv(nodes, edges)}
    if not args.offline:
        with open_driver() as driver:
            result["neo4j"] = integrity_checks(driver)
    write_report("integrity", result)
    return result


def _infer(args):
    from rsbp.graphdb import open_driver, write_report
    from rsbp.inference import (OfflineGraph, compare_backends, evaluate_tests, export_results,
                                load_tests, neo4j_runner)

    graph = OfflineGraph(args.nodes, args.edges)
    tests = load_tests(args.tests)
    if args.offline:
        result = {"backend": "offline", "tests": evaluate_tests(graph.run, graph, tests),
                  "exports": export_results(graph.run, graph)}
    else:
        with open_driver() as driver:
            run = neo4j_runner(driver)
            roles = sorted(n for (l, n) in graph.nodes if l == "JobRole")
            technologies = ["Laravel", "React", "Python", "PostgreSQL", "Kotlin", "Docker"]
            result = {"backend": "neo4j", "tests": evaluate_tests(run, graph, tests),
                      "mismatch_vs_offline": compare_backends(run, graph.run, graph, roles, technologies),
                      "exports": export_results(run, graph)}
    write_report("inference_tests", result)
    return {k: v for k, v in result.items() if k != "tests"} | {
        "tests_passed": f"{result['tests']['passed']}/{result['tests']['total']}"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pipeline semantic network kebutuhan skill IT (FP-RSBP)")
    commands = parser.add_subparsers(dest="command", required=True)
    processed = Path("data/processed")

    audit = commands.add_parser("audit", help="[Agil] Audit CSV Mendeley tanpa mengubahnya")
    audit.add_argument("--data", type=Path, default=Path("resource/mendeley/zzy8v7ggkz-v3/job_sentences.csv"))
    commands.add_parser("preprocess", help="[Agil] Gabung, bersihkan, deduplikasi korpus -> entries.csv")
    split = commands.add_parser("eval-split", help="[Agil] Buat split 100 entri seed=42 + template anotasi")
    split.add_argument("--force", action="store_true", help="Timpa split yang sudah ada")
    score = commands.add_parser("eval-score", help="[Agil] Hitung precision/recall/F1 dari label emas")
    score.add_argument("--gold", type=Path, default=Path("data/annotation/anotasi_final.csv"))
    agree = commands.add_parser("eval-agreement", help="[Agil] Kesepakatan dua anotator")
    agree.add_argument("--a", type=Path, default=Path("data/annotation/anotasi_A.csv"))
    agree.add_argument("--b", type=Path, default=Path("data/annotation/anotasi_B.csv"))
    check = commands.add_parser("eval-validate", help="[Agil] Cek berkas anotasi: kolom, baris, nama baku")
    check.add_argument("--file", type=Path, required=True)
    adjudicate = commands.add_parser("eval-adjudicate", help="[Agil] Gabung anotasi A+B jadi draf final")
    adjudicate.add_argument("--a", type=Path, default=Path("data/annotation/anotasi_A.csv"))
    adjudicate.add_argument("--b", type=Path, default=Path("data/annotation/anotasi_B.csv"))
    tables = commands.add_parser("eval-tables", help="[Agil] Tabel markdown bab 3.8 dari scores.json + agreement.json")
    tables.add_argument("--split", default="test")

    commands.add_parser("check-taxonomy", help="[Andie] Validasi kamus dan siklus taksonomi ISA")

    commands.add_parser("extract", help="[Pradipta] Ekstraksi entitas, JobRole, nodes/edges/evidence")
    unmapped = commands.add_parser("unmapped", help="[Pradipta] Istilah sering pada entri tanpa entitas")
    unmapped.add_argument("--top", type=int, default=60)

    commands.add_parser("check-db", help="[Hisyam] Periksa koneksi Neo4j tanpa menulis data")
    for name, text in (("import", "[Hisyam] Import idempoten nodes/edges ke Neo4j"),
                       ("integrity", "[Hisyam] Cek simpul ganda, tanpa relasi, relasi di luar skema"),
                       ("infer", "[Hisyam] Jalankan 4 aturan inferensi dan kueri uji")):
        command = commands.add_parser(name, help=text)
        command.add_argument("--nodes", type=Path, default=processed / "nodes.csv")
        command.add_argument("--edges", type=Path, default=processed / "edges.csv")
        if name == "import":
            command.add_argument("--twice", action="store_true", help="Import dua kali untuk uji idempotensi")
        else:
            command.add_argument("--offline", action="store_true", help="Pakai CSV saja tanpa Neo4j")
        if name == "infer":
            command.add_argument("--tests", type=Path, default=Path("data/annotation/kueri_uji_inferensi.csv"))

    network = commands.add_parser("network", help="[Maulana] Centrality, Louvain, tabel dan visualisasi")
    network.add_argument("--write-neo4j", action="store_true", help="Simpan skor ke properti node Neo4j")

    explain = commands.add_parser("explain", help="[Semua] Jelaskan bagaimana kesimpulan untuk sebuah peran dicapai")
    explain.add_argument("--role", required=True, help='Nama JobRole, mis. "Backend Developer"')
    explain.add_argument("--entity", help="Skill/Technology yang ditanyakan; kosongkan untuk ringkasan peran")
    explain.add_argument("--max-evidence", type=int, default=2, help="Jumlah kalimat bukti (default 2)")
    explain.add_argument("--include-test", action="store_true",
                         help="Ikutkan kalimat split test (jangan dipakai saat menyetel aturan)")
    explain.add_argument("--teks", action="store_true", help="Cetak penjelasan sebagai teks, bukan JSON")
    return parser


def _utf8_output() -> None:
    # Keluaran memuat ✓/→ dan huruf beraksen; saat dialihkan ke berkas/pipe di Windows, Python memakai
    # cp1252 dan pencetakan gagal. Konsol interaktif tidak terdampak.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure") and (stream.encoding or "").lower().replace("-", "") != "utf8":
            stream.reconfigure(encoding="utf-8")


def main(argv=None) -> int:
    _utf8_output()
    args = build_parser().parse_args(argv)
    try:
        if args.command == "audit":
            result = audit_sentences(args.data)
        elif args.command == "preprocess":
            from rsbp.preprocess import preprocess
            result = preprocess()
        elif args.command == "eval-split":
            from rsbp.evaluate import make_split
            result = make_split(force=args.force)
        elif args.command == "eval-score":
            from rsbp.evaluate import run_scoring
            result = run_scoring(args.gold)
        elif args.command == "eval-agreement":
            from rsbp.evaluate import agreement
            result = agreement(args.a, args.b, out_dir=Path("reports/evaluation"))
        elif args.command == "eval-tables":
            from rsbp.evaluate import bab_tables
            reports = Path("reports/evaluation")
            agree_path = reports / "agreement.json"
            text = bab_tables(json.loads((reports / "scores.json").read_text(encoding="utf-8")),
                              json.loads(agree_path.read_text(encoding="utf-8")) if agree_path.exists() else None,
                              args.split)
            (reports / "tabel_bab.md").write_text(text, encoding="utf-8")
            result = {"output": str(reports / "tabel_bab.md"), "tabel": text}
        elif args.command == "eval-validate":
            from rsbp.evaluate import validate_annotation
            result = validate_annotation(args.file)
        elif args.command == "eval-adjudicate":
            from rsbp.evaluate import prepare_adjudication
            result = prepare_adjudication(args.a, args.b)
        elif args.command == "check-taxonomy":
            from rsbp.taxonomy import check_knowledge, load_knowledge
            result = check_knowledge(load_knowledge())
        elif args.command == "extract":
            from rsbp.extract import extract_corpus
            result = extract_corpus()
        elif args.command == "unmapped":
            from rsbp.extract import unmapped_terms
            result = unmapped_terms(top=args.top)
            # Disimpan agar anotator dapat meninjau celah kamus tanpa membuka prediksi sistem.
            report = Path("reports/extraction/unmapped_terms.json")
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        elif args.command == "network":
            from rsbp.network import run_network
            result = run_network(write_neo4j=args.write_neo4j)
        elif args.command == "explain":
            from rsbp.explain import explain, to_markdown
            result = explain(args.role, args.entity, include_test=args.include_test,
                             max_evidence=args.max_evidence)
            if args.teks:
                print(to_markdown(result) + f"\n(tersimpan di {result['berkas']})")
                return 0
        elif args.command in ("import", "integrity", "infer"):
            from neo4j.exceptions import DriverError, Neo4jError

            handler = {"import": _import, "integrity": _integrity, "infer": _infer}[args.command]
            try:
                result = handler(args)
            except (DriverError, Neo4jError):
                print("Gagal mengakses Neo4j. Periksa server, database, URI, dan kredensial.", file=sys.stderr)
                return 1
        else:
            from neo4j.exceptions import DriverError, Neo4jError

            try:
                result = check_database()
            except (DriverError, Neo4jError):
                print("Gagal mengakses Neo4j. Periksa server, database, URI, dan kredensial.", file=sys.stderr)
                return 1
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    except ModuleNotFoundError as exc:
        owner = OWNERS.get(args.command, "anggota lain")
        print(f"Gagal: modul {exc.name} belum ada di paket ini (bagian {owner}).", file=sys.stderr)
        return 1
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Gagal: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

import argparse
import csv
import json
import os
import sys
from pathlib import Path

from rsbp.data import audit_sentences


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


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Fondasi penelitian semantic network RSBP")
    commands = parser.add_subparsers(dest="command", required=True)
    audit = commands.add_parser("audit", help="Audit CSV utama tanpa mengubahnya")
    audit.add_argument(
        "--data", type=Path,
        default=Path("resource/mendeley/zzy8v7ggkz-v3/job_sentences.csv"),
    )
    commands.add_parser("check-db", help="Periksa koneksi Neo4j tanpa menulis data")
    args = parser.parse_args(argv)
    try:
        if args.command == "audit":
            result = audit_sentences(args.data)
        else:
            from neo4j.exceptions import DriverError, Neo4jError

            try:
                result = check_database()
            except (DriverError, Neo4jError):
                print("Gagal mengakses Neo4j. Periksa server, database, URI, dan kredensial.", file=sys.stderr)
                return 1
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Gagal: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

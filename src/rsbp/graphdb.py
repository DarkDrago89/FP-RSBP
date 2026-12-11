"""Import idempoten ke Neo4j dan pemeriksaan keutuhan graf.

Bagian Hisyam (implementasi Neo4j). Prinsip:

- Label dan tipe relasi Cypher hanya berasal dari whitelist ``SCHEMA`` di bawah, bukan
  dari isi CSV; seluruh nilai data dikirim sebagai parameter (tanpa interpolasi teks).
- ``MERGE`` pada identitas ``(label, name)`` lalu ``SET`` hasil agregasi, sehingga import
  ulang input yang sama tidak mengubah jumlah node/relasi maupun bobot.
- Relasi/node milik versi import sebelumnya yang tidak ada lagi di CSV dibersihkan
  berdasarkan ``import_version`` (hash isi CSV), bukan dengan menghapus seluruh database.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
from collections import Counter
from pathlib import Path

LABELS = ("JobRole", "Domain", "Skill", "Technology")
SCHEMA = {
    "ISA": {("Technology", "Domain"), ("Domain", "Domain")},
    "PART_OF": {("Skill", "Domain")},
    "REQUIRES_DOMAIN": {("JobRole", "Domain")},
    "REQUIRES_SKILL": {("JobRole", "Skill")},
    "USES_TECH": {("JobRole", "Technology"), ("Skill", "Technology")},
    "CO_OCCURS_WITH": {("Skill", "Skill"), ("Skill", "Technology"),
                       ("Technology", "Skill"), ("Technology", "Technology")},
}
SCHEMA_FILE = Path("cypher/00-schema.cypher")
BATCH = 500


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _int(value: str) -> int | None:
    return int(value) if str(value).strip() not in ("", "None") else None


def load_graph_csv(nodes_path: Path, edges_path: Path) -> tuple[list[dict], list[dict], str]:
    nodes, edges = _read(nodes_path), _read(edges_path)
    digest = hashlib.sha256(nodes_path.read_bytes() + edges_path.read_bytes()).hexdigest()[:16]
    return nodes, edges, digest


def check_graph_csv(nodes: list[dict], edges: list[dict]) -> dict:
    """Pemeriksaan keutuhan sebelum import (tanpa database)."""
    anomalies = Counter()
    keys = Counter((n["label"], n["name"]) for n in nodes)
    anomalies["node_ganda"] = sum(c - 1 for c in keys.values() if c > 1)
    anomalies["label_di_luar_skema"] = sum(1 for n in nodes if n["label"] not in LABELS)
    anomalies["node_tanpa_nama"] = sum(1 for n in nodes if not n["name"].strip())
    seen_edges, touched = Counter(), set()
    for e in edges:
        start, end = (e["start_label"], e["start_name"]), (e["end_label"], e["end_name"])
        if (start[0], end[0]) not in SCHEMA.get(e["type"], set()):
            anomalies["relasi_di_luar_skema"] += 1
        if start not in keys or end not in keys:
            anomalies["relasi_ke_node_tidak_ada"] += 1
        if e["type"] == "CO_OCCURS_WITH":
            if start == end:
                anomalies["co_occurs_self_loop"] += 1
            pair = tuple(sorted((start, end)))
            seen_edges[("CO_OCCURS_WITH", pair)] += 1
        else:
            seen_edges[(e["type"], start, end)] += 1
        touched.update((start, end))
    anomalies["relasi_ganda"] = sum(c - 1 for c in seen_edges.values() if c > 1)
    isolated = [f"{l}:{n}" for (l, n) in keys if (l, n) not in touched]
    return {"anomalies": dict(anomalies), "anomaly_total": sum(anomalies.values()),
            "isolated_nodes": len(isolated), "isolated_examples": isolated[:10],
            "nodes": len(nodes), "edges": len(edges)}


def open_driver():
    from neo4j import GraphDatabase

    password = os.environ.get("NEO4J_PASSWORD")
    if not password:
        raise ValueError("Isi environment NEO4J_PASSWORD sebelum mengakses database.")
    return GraphDatabase.driver(os.environ.get("NEO4J_URI", "bolt://localhost:7687"),
                                auth=(os.environ.get("NEO4J_USER", "neo4j"), password),
                                connection_timeout=10)


def database_name() -> str:
    return os.environ.get("NEO4J_DATABASE", "neo4j")


def schema_statements(path: Path = SCHEMA_FILE) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return [s.strip() for s in text.split(";") if s.strip().upper().startswith("CREATE CONSTRAINT")]


def _batches(rows: list[dict], size: int = BATCH):
    for start in range(0, len(rows), size):
        yield rows[start:start + size]


def node_query(label: str) -> str:
    if label not in LABELS:
        raise ValueError(f"Label di luar skema: {label}")
    return (f"UNWIND $rows AS row MERGE (n:{label} {{name: row.name}}) "
            "SET n.frequency = row.frequency, n.frequency_primary = row.frequency_primary, "
            "n.entries = row.entries, n.level = row.level, n.origin = row.origin, "
            "n.import_version = $version")


def edge_query(kind: str, start_label: str, end_label: str) -> str:
    if (start_label, end_label) not in SCHEMA.get(kind, set()):
        raise ValueError(f"Relasi di luar skema: {start_label}-[{kind}]->{end_label}")
    weight = "r.weight = row.frequency, " if kind == "CO_OCCURS_WITH" else ""
    return (f"UNWIND $rows AS row MATCH (a:{start_label} {{name: row.start}}) "
            f"MATCH (b:{end_label} {{name: row.end}}) MERGE (a)-[r:{kind}]->(b) "
            f"SET {weight}r.frequency = row.frequency, r.frequency_primary = row.frequency_primary, "
            "r.explicit_frequency = row.explicit_frequency, r.origin = row.origin, r.rule = row.rule, "
            "r.import_version = $version")


def import_graph(driver, nodes_path: Path = Path("data/processed/nodes.csv"),
                 edges_path: Path = Path("data/processed/edges.csv")) -> dict:
    nodes, edges, version = load_graph_csv(nodes_path, edges_path)
    precheck = check_graph_csv(nodes, edges)
    if precheck["anomaly_total"]:
        raise ValueError(f"CSV graf tidak lolos pemeriksaan: {precheck['anomalies']}")

    with driver.session(database=database_name()) as session:
        for statement in schema_statements():
            session.run(statement).consume()
        for label in LABELS:
            rows = [{"name": n["name"], "frequency": _int(n["frequency"]) or 0,
                     "frequency_primary": _int(n["frequency_primary"]) or 0,
                     "entries": _int(n["entries"]) or 0, "level": _int(n["level"]),
                     "origin": n["origin"]} for n in nodes if n["label"] == label]
            for batch in _batches(rows):
                session.run(node_query(label), rows=batch, version=version).consume()
        groups: dict[tuple, list] = {}
        for e in edges:
            groups.setdefault((e["type"], e["start_label"], e["end_label"]), []).append({
                "start": e["start_name"], "end": e["end_name"], "frequency": _int(e["frequency"]) or 0,
                "frequency_primary": _int(e["frequency_primary"]),
                "explicit_frequency": _int(e["explicit_frequency"]), "origin": e["origin"], "rule": e["rule"],
            })
        for (kind, start_label, end_label), rows in sorted(groups.items()):
            for batch in _batches(rows):
                session.run(edge_query(kind, start_label, end_label), rows=batch, version=version).consume()
        # Bersihkan sisa import versi lama (hanya label/relasi milik skema proyek).
        stale_edges = session.run(
            "MATCH (a)-[r]->(b) WHERE type(r) IN $types AND r.import_version <> $version "
            "DELETE r RETURN count(*) AS n", types=list(SCHEMA), version=version).single()["n"]
        stale_nodes = session.run(
            "MATCH (n) WHERE any(l IN labels(n) WHERE l IN $labels) AND n.import_version <> $version "
            "DETACH DELETE n RETURN count(*) AS n", labels=list(LABELS), version=version).single()["n"]
        stats = graph_stats(session)
    return {"import_version": version, "stale_edges_removed": stale_edges,
            "stale_nodes_removed": stale_nodes, **stats}


def graph_stats(session) -> dict:
    nodes = {r["label"]: r["n"] for r in session.run(
        "MATCH (n) UNWIND labels(n) AS label RETURN label, count(*) AS n ORDER BY label")}
    edges = {r["type"]: r["n"] for r in session.run(
        "MATCH ()-[r]->() RETURN type(r) AS type, count(*) AS n ORDER BY type")}
    weights = session.run(
        "MATCH ()-[r:CO_OCCURS_WITH]->() RETURN sum(r.weight) AS w").single()["w"]
    frequency = session.run(
        "MATCH ()-[r:REQUIRES_SKILL]->() RETURN sum(r.frequency) AS f").single()["f"]
    return {"nodes": nodes, "edges": edges, "co_occurs_weight_sum": weights,
            "requires_skill_frequency_sum": frequency}


INTEGRITY_QUERIES = {
    "node_ganda": "MATCH (n) WHERE any(l IN labels(n) WHERE l IN $labels) "
                  "WITH labels(n)[0] AS label, n.name AS name, count(*) AS c WHERE c > 1 RETURN sum(c - 1) AS n",
    "node_multi_label": "MATCH (n) WHERE size(labels(n)) > 1 RETURN count(n) AS n",
    "node_tanpa_nama": "MATCH (n) WHERE n.name IS NULL OR trim(n.name) = '' RETURN count(n) AS n",
    "node_tanpa_relasi": "MATCH (n) WHERE any(l IN labels(n) WHERE l IN $labels) AND NOT (n)--() RETURN count(n) AS n",
    "siklus_isa": "MATCH (d:Domain) WHERE EXISTS { MATCH (d)-[:ISA*1..10]->(d) } RETURN count(d) AS n",
    "co_occurs_self_loop": "MATCH (a)-[r:CO_OCCURS_WITH]->(a) RETURN count(r) AS n",
    "co_occurs_dua_arah": "MATCH (a)-[:CO_OCCURS_WITH]->(b)-[:CO_OCCURS_WITH]->(a) "
                          "WHERE elementId(a) < elementId(b) RETURN count(*) AS n",
    "teknologi_tanpa_domain_akar": "MATCH (t:Technology) WHERE NOT EXISTS "
                                   "{ MATCH (t)-[:ISA*1..]->(d:Domain) WHERE d.level = 1 } RETURN count(t) AS n",
}


def integrity_checks(driver) -> dict:
    result = {}
    with driver.session(database=database_name()) as session:
        for name, query in INTEGRITY_QUERIES.items():
            result[name] = session.run(query, labels=list(LABELS)).single()["n"]
        combos = session.run(
            "MATCH (a)-[r]->(b) RETURN type(r) AS t, labels(a)[0] AS la, labels(b)[0] AS lb, count(*) AS c")
        result["relasi_di_luar_skema"] = sum(
            r["c"] for r in combos if (r["la"], r["lb"]) not in SCHEMA.get(r["t"], set()))
        isolated = session.run(
            "MATCH (n) WHERE any(l IN labels(n) WHERE l IN $labels) AND NOT (n)--() "
            "RETURN labels(n)[0] + ':' + n.name AS node LIMIT 20", labels=list(LABELS))
        examples = [r["node"] for r in isolated]
    anomalies = {k: v for k, v in result.items() if k != "node_tanpa_relasi"}
    return {"checks": result, "anomaly_total": sum(anomalies.values()),
            "isolated_examples": examples}


def write_report(name: str, payload: dict, report_dir: Path = Path("reports/neo4j")) -> Path:
    report_dir.mkdir(parents=True, exist_ok=True)
    path = report_dir / f"{name}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    return path

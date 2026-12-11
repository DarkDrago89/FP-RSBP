"""Menjalankan empat aturan inferensi dan kueri uji ketepatannya.

Bagian Hisyam (inferensi). Kueri Cypher dibaca dari ``cypher/10-inferensi.cypher``.
``OfflineGraph`` adalah cermin Python atas aturan yang sama dari ``nodes.csv``/``edges.csv``;
dipakai untuk tes tanpa database dan untuk memeriksa bahwa Neo4j mengembalikan hasil yang sama.
"""

from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from pathlib import Path

QUERY_FILE = Path("cypher/10-inferensi.cypher")
TEST_FILE = Path("data/annotation/kueri_uji_inferensi.csv")
KEY_COLUMN = {
    "domain_inheritance": "domain", "implicit_technology": "teknologi", "core_skill": "skill",
    "complementary": "rekomendasi", "top_skills": "skill",
    "complementary_technology": "teknologi_pelengkap",
}
MIN_WEIGHT = 3
LIMIT = 10


def load_queries(path: Path = QUERY_FILE) -> dict[str, str]:
    queries, name, lines = {}, None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("// name:"):
            if name:
                queries[name] = "\n".join(lines).strip().rstrip(";")
            name, lines = line.split(":", 1)[1].strip(), []
        elif name and not line.startswith("//"):
            lines.append(line)
    if name:
        queries[name] = "\n".join(lines).strip().rstrip(";")
    return queries


def core_skill_threshold(frequencies: list[int], role_entries: int) -> tuple[int, float]:
    """Ambang aturan skill inti untuk satu peran: (frekuensi minimum, proporsi minimum).

    ``frequencies`` = frekuensi REQUIRES_SKILL peran ini (satu nilai per skill),
    ``role_entries`` = jumlah entri yang ditetapkan ke peran ini.
    """
    # TODO(human): pilih aturan ambang setelah melihat distribusi frekuensi
    # (reports/inference/distribusi_frekuensi.json). Default sementara: kuartil atas
    # frekuensi skill peran tersebut, minimal 3 kalimat, dan minimal 5% entri peran.
    if not frequencies or role_entries <= 0:
        return (math.inf, 1.0)
    ordered = sorted(frequencies)
    q3 = ordered[min(len(ordered) - 1, int(0.75 * len(ordered)))]
    return (max(3, q3), 0.05)


class OfflineGraph:
    """Implementasi Python dari aturan di cypher/10-inferensi.cypher (untuk verifikasi)."""

    def __init__(self, nodes_path: Path = Path("data/processed/nodes.csv"),
                 edges_path: Path = Path("data/processed/edges.csv")):
        with nodes_path.open(encoding="utf-8") as stream:
            self.nodes = {(r["label"], r["name"]): r for r in csv.DictReader(stream)}
        with edges_path.open(encoding="utf-8") as stream:
            self.edges = list(csv.DictReader(stream))
        self.isa = defaultdict(list)
        self.out = defaultdict(list)
        self.cooc = defaultdict(dict)
        for e in self.edges:
            start, end = (e["start_label"], e["start_name"]), (e["end_label"], e["end_name"])
            if e["type"] == "ISA":
                self.isa[start].append(end)
            elif e["type"] == "CO_OCCURS_WITH":
                self.cooc[start][end] = int(e["frequency"])
                self.cooc[end][start] = int(e["frequency"])
            self.out[(start, e["type"])].append((end, e))

    def _isa_paths(self, start):
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            for parent in self.isa.get(node, []):
                yield parent, path + [parent]
                stack.append((parent, path + [parent]))

    def domain_inheritance(self, technology: str, **_):
        rows = [{"teknologi": technology, "domain": d[1], "jarak": len(p) - 1,
                 "jalur": [n[1] for n in p]} for d, p in self._isa_paths(("Technology", technology))]
        return sorted(rows, key=lambda r: (r["jarak"], r["domain"]))

    def _role_edges(self, role: str, kind: str):
        return self.out.get((("JobRole", role), kind), [])

    def implicit_technology(self, role: str, **_):
        domains = {end for end, _ in self._role_edges(role, "REQUIRES_DOMAIN")}
        uses = {end[1]: int(e["frequency"]) for end, e in self._role_edges(role, "USES_TECH")}
        found = {}
        for (label, name) in self.nodes:
            if label != "Technology":
                continue
            for domain, path in self._isa_paths((label, name)):
                if domain in domains:
                    best = found.setdefault(name, {"jarak": len(path) - 1, "domain_peran": set()})
                    best["jarak"] = min(best["jarak"], len(path) - 1)
                    best["domain_peran"].add(domain[1])
        rows = [{"teknologi": name, "domain_peran": sorted(v["domain_peran"]), "jarak": v["jarak"],
                 "bukti_eksplisit": uses.get(name, 0),
                 "frekuensi_korpus": int(self.nodes[("Technology", name)]["frequency"]),
                 "status": "eksplisit" if name in uses else "kandidat"} for name, v in found.items()]
        return sorted(rows, key=lambda r: (-r["bukti_eksplisit"], -r["frekuensi_korpus"], r["teknologi"]))

    def role_entries(self, role: str) -> int:
        node = self.nodes.get(("JobRole", role))
        return int(node["frequency"]) if node else 0

    def skill_frequencies(self, role: str) -> list[int]:
        return [int(e["frequency"]) for _, e in self._role_edges(role, "REQUIRES_SKILL")]

    def core_skill(self, role: str, min_frequency: int, min_share: float, **_):
        total = self.role_entries(role)
        rows = []
        for end, e in self._role_edges(role, "REQUIRES_SKILL"):
            frequency = int(e["frequency"])
            share = frequency / total if total else 0
            if frequency >= min_frequency and share >= min_share:
                rows.append({"skill": end[1], "frekuensi": frequency, "proporsi": round(share, 4)})
        return sorted(rows, key=lambda r: (-r["frekuensi"], r["skill"]))

    def complementary(self, role: str, min_frequency: int, min_weight: int, limit: int, **_):
        required = {}
        for kind in ("REQUIRES_SKILL", "USES_TECH"):
            for end, e in self._role_edges(role, kind):
                required[end] = int(e["frequency"])
        triggers = [node for node, freq in required.items() if freq >= min_frequency]
        scores, reasons = defaultdict(int), defaultdict(set)
        for x in triggers:
            for y, weight in self.cooc.get(x, {}).items():
                if weight >= min_weight and required.get(y, 0) < min_frequency:
                    scores[y] += weight
                    reasons[y].add(x[1])
        rows = [{"rekomendasi": y[1], "jenis": y[0], "skor": s, "jumlah_pemicu": len(reasons[y]),
                 "karena": sorted(reasons[y])[:5]} for y, s in scores.items()]
        return sorted(rows, key=lambda r: (-r["skor"], r["rekomendasi"]))[:limit]

    def top_skills(self, role: str, **_):
        rows = [{"skill": end[1], "frekuensi": int(e["frequency"])}
                for end, e in self._role_edges(role, "REQUIRES_SKILL")]
        return sorted(rows, key=lambda r: (-r["frekuensi"], r["skill"]))[:10]

    def complementary_technology(self, technology: str, **_):
        rows = [{"teknologi_pelengkap": y[1], "bobot": w}
                for y, w in self.cooc.get(("Technology", technology), {}).items() if y[0] == "Technology"]
        return sorted(rows, key=lambda r: (-r["bobot"], r["teknologi_pelengkap"]))[:10]

    def run(self, rule: str, params: dict) -> list[dict]:
        return getattr(self, rule)(**params)


def role_parameters(graph: OfflineGraph, role: str) -> dict:
    min_frequency, min_share = core_skill_threshold(graph.skill_frequencies(role), graph.role_entries(role))
    if math.isinf(min_frequency):
        min_frequency = 10 ** 9
    return {"role": role, "min_frequency": int(min_frequency), "min_share": float(min_share),
            "min_weight": MIN_WEIGHT, "limit": LIMIT}


def neo4j_runner(driver, queries: dict | None = None):
    from rsbp.graphdb import database_name

    queries = queries or load_queries()

    def run(rule: str, params: dict) -> list[dict]:
        with driver.session(database=database_name()) as session:
            return [record.data() for record in session.run(queries[rule], **params)]
    return run


def load_tests(path: Path = TEST_FILE) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def _params(test: dict, graph: OfflineGraph) -> dict:
    if test["role"]:
        params = role_parameters(graph, test["role"])
    else:
        params = {"min_frequency": 1, "min_share": 0.0, "min_weight": MIN_WEIGHT, "limit": LIMIT}
    params["technology"] = test["technology"] or None
    params.setdefault("role", test["role"] or None)
    return params


def evaluate_tests(run, graph: OfflineGraph, tests: list[dict]) -> dict:
    """Bandingkan hasil kueri dengan jawaban manual (contains/not_contains/empty/nonempty)."""
    results = []
    for test in tests:
        rows = run(test["rule"], _params(test, graph))
        values = {str(row[KEY_COLUMN[test["rule"]]]) for row in rows}
        expect, value = test["expect"], test["value"]
        passed = {
            "contains": value in values, "not_contains": value not in values,
            "empty": not rows, "nonempty": bool(rows),
        }[expect]
        results.append({"test_id": test["test_id"], "rule": test["rule"], "expect": expect,
                        "value": value, "passed": passed, "returned": len(rows)})
    passed = sum(r["passed"] for r in results)
    return {"total": len(results), "passed": passed,
            "accuracy": round(passed / len(results), 4) if results else None, "results": results}


def compare_backends(run_a, run_b, graph: OfflineGraph, roles: list[str], technologies: list[str]) -> list[dict]:
    """Konsistensi Neo4j vs cermin Python: himpunan kolom kunci harus sama."""
    mismatches = []
    for rule, key in KEY_COLUMN.items():
        subjects = technologies if rule in ("domain_inheritance", "complementary_technology") else roles
        for subject in subjects:
            params = (role_parameters(graph, subject) if subject in roles
                      else {"technology": subject, "role": None})
            left = sorted(str(r[key]) for r in run_a(rule, params))
            right = sorted(str(r[key]) for r in run_b(rule, params))
            if left != right:
                mismatches.append({"rule": rule, "subject": subject,
                                   "only_a": sorted(set(left) - set(right))[:10],
                                   "only_b": sorted(set(right) - set(left))[:10]})
    return mismatches


def export_results(run, graph: OfflineGraph, out_dir: Path = Path("reports/inference")) -> dict:
    """Simpan hasil empat aturan untuk setiap peran + distribusi frekuensi untuk ambang."""
    out_dir.mkdir(parents=True, exist_ok=True)
    roles = sorted(name for (label, name) in graph.nodes if label == "JobRole" and graph.role_entries(name))
    summary, distribution = {}, {}
    for rule in ("implicit_technology", "core_skill", "complementary", "top_skills"):
        rows_out = []
        for role in roles:
            params = role_parameters(graph, role)
            for row in run(rule, params):
                rows_out.append({"role": role, **{k: json.dumps(v, ensure_ascii=False)
                                                  if isinstance(v, (list, dict)) else v
                                                  for k, v in row.items()}})
        if rows_out:
            with (out_dir / f"{rule}.csv").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows_out[0]))
                writer.writeheader()
                writer.writerows(rows_out)
        summary[rule] = len(rows_out)
    for role in roles:
        frequencies = sorted(graph.skill_frequencies(role), reverse=True)
        params = role_parameters(graph, role)
        distribution[role] = {"entries": graph.role_entries(role), "skills": len(frequencies),
                              "frequencies_desc": frequencies[:30],
                              "threshold": [params["min_frequency"], params["min_share"]]}
    (out_dir / "distribusi_frekuensi.json").write_text(
        json.dumps(distribution, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"roles": len(roles), "rows": summary}

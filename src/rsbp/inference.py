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
# R4: skor = jumlah NPMI lima pemicu terkuat, yaitu persis pemicu yang ditampilkan sebagai alasan ("karena").
TOP_TRIGGERS = 5
# Ambang R3 (lihat core_skill_threshold dan docs/laporan/bab-irisan-agil.md untuk uji sensitivitas).
CORE_QUANTILE = 0.75
CORE_MIN_FREQUENCY = 3
CORE_MIN_SHARE = 0.05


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

    Aturan (ditetapkan 12 Des 2026 dari distribusi frekuensi 23 peran):

    - frekuensi minimum = kuartil atas frekuensi skill peran itu, tetapi tidak kurang dari 3.
      Kuartil 0,70 dan 0,75 memberi skill inti yang identik untuk ke-23 peran (wilayah stabil),
      sedangkan 0,80 memotong peran berdistribusi datar secara acak (DevOps 13 -> 7 skill).
      Batas bawah 3 = minimal tiga entri independen; batas 5 membuang skill yang jelas inti pada
      peran kecil (Security Engineer tinggal 2, QA Engineer tinggal 3).
    - proporsi minimum = 5% entri peran, ambang support yang lazim. Pada peran besar proporsi
      inilah yang menentukan (4% -> 162, 5% -> 131, 6% -> 106 skill inti untuk semua peran).
    """
    if not frequencies or role_entries <= 0:
        return (math.inf, 1.0)
    ordered = sorted(frequencies)
    upper_quartile = ordered[min(len(ordered) - 1, int(CORE_QUANTILE * len(ordered)))]
    return (max(CORE_MIN_FREQUENCY, upper_quartile), CORE_MIN_SHARE)


def _count_entries(path: Path) -> int:
    """N untuk skor R4: jumlah entri dalam cakupan (basis frekuensi simpul dan bobot co-occurrence)."""
    if not path.exists():
        return 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return sum(1 for row in csv.DictReader(stream) if row.get("in_scope", "1") == "1")


def lift(weight: int, freq_x: int, freq_y: int, total: int) -> float:
    """Berapa kali x dan y muncul bersama dibanding bila keduanya independen."""
    return weight * total / (freq_x * freq_y) if freq_x and freq_y else 0.0


def npmi(weight: int, freq_x: int, freq_y: int, total: int) -> float:
    """PMI ternormalisasi (Bouma, 2009): ln(lift) / ln(N / bobot), dalam rentang [-1, 1].

    1 = x dan y selalu muncul bersama, 0 = independen, negatif = saling menghindari. Pembagi
    ln(N / bobot) membesar untuk pasangan langka, sehingga lift tinggi dari segelintir entri
    (efek AJAX) tidak lagi mendominasi, dan nilai per pemicu terbatas di 1.
    """
    if not (weight and freq_x and freq_y) or weight >= total:
        return 0.0
    return math.log(lift(weight, freq_x, freq_y, total)) / math.log(total / weight)


class OfflineGraph:
    """Implementasi Python dari aturan di cypher/10-inferensi.cypher (untuk verifikasi)."""

    def __init__(self, nodes_path: Path = Path("data/processed/nodes.csv"),
                 edges_path: Path = Path("data/processed/edges.csv"), total_entries: int | None = None):
        with nodes_path.open(encoding="utf-8") as stream:
            self.nodes = {(r["label"], r["name"]): r for r in csv.DictReader(stream)}
        self.total_entries = total_entries or _count_entries(nodes_path.parent / "entries.csv") or \
            max((int(r["frequency"] or 0) for r in self.nodes.values()), default=1)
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

    def complementary(self, role: str, min_frequency: int, min_weight: int, limit: int,
                      total_entries: int | None = None, **_):
        """R4: skor = jumlah NPMI y terhadap lima kebutuhan kuat x terkuatnya (bobot >= min_weight).

        Bobot mentah memihak skill generik (hub). Jumlah lift memihak entitas langka yang ikut di
        daftar tag panjang (efek AJAX: 21 entri, 19 pemicu). NPMI menormalkan kelangkaan, dan hanya
        TOP_TRIGGERS pemicu terkuat yang dijumlahkan sehingga keluasan dukungan tidak mendominasi
        (Objective-C tetap pelengkap Mobile Developer). Skor = jumlah nilai pemicu di kolom "karena".
        """
        total = total_entries or self.total_entries
        freq = lambda node: int(self.nodes[node]["frequency"] or 0)
        required = {}
        for kind in ("REQUIRES_SKILL", "USES_TECH"):
            for end, e in self._role_edges(role, kind):
                required[end] = int(e["frequency"])
        triggers = [node for node, f in required.items() if f >= min_frequency]
        reasons = defaultdict(dict)
        for x in triggers:
            for y, weight in self.cooc.get(x, {}).items():
                if weight >= min_weight and required.get(y, 0) < min_frequency:
                    reasons[y][x[1]] = npmi(weight, freq(x), freq(y), total)
        rows = []
        for y, by_trigger in reasons.items():
            ranked = sorted(by_trigger.items(), key=lambda t: (-t[1], t[0]))[:TOP_TRIGGERS]
            score = 0.0
            for _, value in ranked:          # urutan penjumlahan sama dengan reduce() di Cypher
                score += value
            rows.append({"rekomendasi": y[1], "jenis": y[0], "skor": round(score, 3),
                         "jumlah_pemicu": len(by_trigger), "karena": [name for name, _ in ranked]})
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
            "min_weight": MIN_WEIGHT, "limit": LIMIT, "total_entries": graph.total_entries}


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
        params = {"min_frequency": 1, "min_share": 0.0, "min_weight": MIN_WEIGHT, "limit": LIMIT,
                  "total_entries": graph.total_entries}
    params["technology"] = test["technology"] or None
    params.setdefault("role", test["role"] or None)
    return params


def evaluate_tests(run, graph: OfflineGraph, tests: list[dict]) -> dict:
    """Bandingkan hasil kueri dengan jawaban manual (contains/not_contains/empty/nonempty)."""
    results = []
    for test in tests:
        rows = run(test["rule"], _params(test, graph))
        key = KEY_COLUMN[test["rule"]]
        values = {str(row[key]) for row in rows}
        expect, value = test["expect"], test["value"]
        # eksplisit/kandidat (R2): entitas harus muncul DENGAN status itu, sehingga kandidat
        # hasil taksonomi tidak pernah lolos sebagai kebutuhan pasti, dan sebaliknya.
        statuses = {row.get("status") for row in rows if str(row[key]) == value}
        passed = {
            "contains": value in values, "not_contains": value not in values,
            "empty": not rows, "nonempty": bool(rows),
            "eksplisit": "eksplisit" in statuses, "kandidat": "kandidat" in statuses,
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

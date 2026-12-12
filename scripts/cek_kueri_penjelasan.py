"""Cocokkan kueri penjelasan Neo4j (cypher/50-penjelasan.cypher) dengan `rsbp explain`.

    python scripts\\cek_kueri_penjelasan.py        # butuh Neo4j dan NEO4J_PASSWORD

Untuk setiap peran yang punya entri, entitas uji dipilih otomatis dari basis pengetahuan:
teknologi eksplisit, kandidat, dan yang tidak tersimpulkan; skill inti dan bukan skill inti;
pelengkap teratas dan entitas yang bukan pelengkap. Jawaban Neo4j (E1-E5) harus sama dengan
penjelasan Python. Kueri graf_* juga dijalankan untuk memastikan bisa digambar.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from rsbp.explain import Explainer
from rsbp.graphdb import database_name, open_driver
from rsbp.inference import load_queries, role_parameters

QUERIES = load_queries(Path("cypher/50-penjelasan.cypher"))


def pick_entities(x: Explainer, role: str, params: dict) -> list[str]:
    implicit = x.graph.implicit_technology(role)
    explicit = [r["teknologi"] for r in implicit if r["status"] == "eksplisit"][:3]
    candidate = [r["teknologi"] for r in implicit if r["status"] == "kandidat"][:2]
    inferred = {r["teknologi"] for r in implicit}
    outside = sorted(n for (l, n) in x.graph.nodes if l == "Technology" and n not in inferred)[:1]
    core = [r["skill"] for r in x.graph.core_skill(**params)][:2]
    skills = sorted(n for (l, n) in x.graph.nodes if l == "Skill")
    not_core = [s for s in skills if s not in core][:2]
    comp = [r["rekomendasi"] for r in x.graph.complementary(**params)][:3]
    return list(dict.fromkeys(explicit + candidate + outside + core + not_core + comp))


def main() -> int:
    x = Explainer()
    roles = sorted(n for (l, n) in x.graph.nodes if l == "JobRole" and x.graph.role_entries(n))
    problems, checks, graphs = [], 0, 0
    with open_driver() as driver, driver.session(database=database_name()) as session:
        run = lambda name, **p: [r.data() for r in session.run(QUERIES[name], **p)]
        for role in roles:
            params = role_parameters(x.graph, role)
            base = {"role": role, "min_frequency": params["min_frequency"], "min_share": params["min_share"],
                    "min_weight": params["min_weight"], "limit": params["limit"],
                    "total_entries": params["total_entries"]}
            summary = {c["aturan"][:2]: c for c in x.explain(role)["kesimpulan"]}
            e5 = run("jelaskan_peran", **base)
            if {r["domain"] for r in e5} != set(summary["R1"]["angka"]["domain_peran"]) or \
                    any(r["entri"] != x.graph.role_entries(role) for r in e5):
                problems.append({"peran": role, "kueri": "jelaskan_peran"})
            checks += 1
            for entity in pick_entities(x, role, params):
                p = {**base, "entity": entity}
                rules = {c["aturan"][:2]: c for c in x.explain(role, entity)["kesimpulan"]}
                label = x.explain(role, entity)["entitas"]["label"]
                e1 = {tuple(r["jalur"]) for r in run("jelaskan_pewarisan", **p)}
                if e1 != {tuple(c) for c in rules["R1"]["angka"]["semua_jalur"]}:
                    problems.append({"peran": role, "entitas": entity, "kueri": "jelaskan_pewarisan"})
                if label == "Technology":
                    row = run("jelaskan_teknologi_implisit", **p)[0]
                    want = rules["R2"]["angka"].get("status", "tidak disimpulkan") if rules["R2"]["hasil"] \
                        else "tidak disimpulkan"
                    if row["status"] != want or (rules["R2"]["hasil"] and (
                            row["bukti_eksplisit"] != rules["R2"]["angka"]["bukti_eksplisit"]
                            or len(row["jalur"]) != len(rules["R2"]["angka"]["jalur"]))):
                        problems.append({"peran": role, "entitas": entity, "kueri": "jelaskan_teknologi_implisit",
                                         "neo4j": row["status"], "python": want})
                    graphs += bool(session.run(QUERIES["graf_penjelasan_teknologi"], **p).peek()) or want == "tidak disimpulkan"
                else:
                    row = run("jelaskan_skill_inti", **p)[0]
                    if row["skill_inti"] != rules["R3"]["hasil"] or row["frekuensi"] != rules["R3"]["angka"]["frekuensi"]:
                        problems.append({"peran": role, "entitas": entity, "kueri": "jelaskan_skill_inti"})
                    graphs += bool(session.run(QUERIES["graf_penjelasan_skill"], **p).peek())
                row = run("jelaskan_pelengkap", **p)[0]
                r4 = rules["R4"]
                want = ("pelengkap" if r4["hasil"] else
                        "sudah kebutuhan kuat" if "sudah menjadi kebutuhan kuat" in r4["alasan"] else "bukan pelengkap")
                same = row["status"] == want and (not r4["hasil"] or (
                    row["skor"] == r4["angka"]["skor"] and sorted(row["karena"]) == sorted(r4["angka"]["karena"])))
                if not same:
                    problems.append({"peran": role, "entitas": entity, "kueri": "jelaskan_pelengkap",
                                     "neo4j": [row["status"], row["skor"]], "python": [want, r4["angka"].get("skor")]})
                if r4["hasil"]:
                    graphs += bool(session.run(QUERIES["graf_penjelasan_pelengkap"], **p).peek())
                checks += 1
    result = {"peran": len(roles), "pasangan_peran_entitas": checks - len(roles), "kueri_graf_berhasil": graphs,
              "ketidakcocokan": len(problems), "contoh": problems[:10]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())

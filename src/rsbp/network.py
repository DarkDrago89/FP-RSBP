"""Analisis jaringan Skill/Technology: centrality, Louvain, tabel top-10, dan visualisasi.

Bagian Maulana (analisis jaringan). Proyeksi = graf tak berarah Skill/Technology dengan
relasi CO_OCCURS_WITH (bobot = jumlah entri yang memuat pasangan), tanpa node Domain/JobRole.

- Degree = jumlah tetangga (tak berbobot); strength = jumlah bobot (dilaporkan terpisah).
- Closeness & betweenness: tak berbobot. Varian berbobot memakai jarak 1/weight, terpisah.
- PageRank & Louvain memakai ``weight`` sebagai kekuatan. Louvain ``seed=42``.
- Sensitivitas: gabungan vs primer saja vs gabungan tanpa baris berflag; stabilitas seed.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import networkx as nx

SEED = 42
CONFIGS = {
    "gabungan": {"corpus": None, "exclude_flagged": False},
    "primer": {"corpus": "primer", "exclude_flagged": False},
    "gabungan_tanpa_flag": {"corpus": None, "exclude_flagged": True},
}
METRICS = ("degree", "closeness", "betweenness", "pagerank")
METRIC_LABEL = {"degree": "Degree (jumlah tetangga)", "closeness": "Closeness",
                "betweenness": "Betweenness", "pagerank": "PageRank (berbobot)"}
# Palet kategorikal tervalidasi (dataviz reference, 3 slot pertama lolos all-pairs).
COMMUNITY_COLORS = ("#257de0", "#f47230", "#00b894")
OTHER_COLOR = "#b4b4b4"
TEXT = "#191919"
TEXT_MUTED = "#666666"


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def build_projection(evidence_path: Path = Path("data/processed/evidence.csv"), corpus: str | None = None,
                     exclude_flagged: bool = False) -> nx.Graph:
    """Bangun proyeksi dari evidence: satu pasangan unik per entri, bobot = jumlah entri."""
    per_entry = defaultdict(set)
    for row in _read(evidence_path):
        if row["label"] not in ("Skill", "Technology"):
            continue
        if corpus and row["corpus"] != corpus:
            continue
        if exclude_flagged and row["flag"]:
            continue
        per_entry[row["entry_id"]].add((row["label"], row["name"]))
    graph = nx.Graph()
    frequency = Counter()
    for entities in per_entry.values():
        frequency.update(entities)
        for a, b in combinations(sorted(entities), 2):
            if graph.has_edge(a, b):
                graph[a][b]["weight"] += 1
            else:
                graph.add_edge(a, b, weight=1)
    for node, count in frequency.items():
        graph.add_node(node, label=node[0], name=node[1], frequency=count)
    return graph


def compute_metrics(graph: nx.Graph, seed: int = SEED) -> tuple[dict, list[set]]:
    for _, _, data in graph.edges(data=True):
        data["distance"] = 1.0 / data["weight"]
    metrics = {node: {} for node in graph}
    degree = dict(graph.degree())
    strength = dict(graph.degree(weight="weight"))
    centrality = nx.degree_centrality(graph)
    closeness = nx.closeness_centrality(graph)
    betweenness = nx.betweenness_centrality(graph, normalized=True)
    closeness_w = nx.closeness_centrality(graph, distance="distance")
    betweenness_w = nx.betweenness_centrality(graph, normalized=True, weight="distance")
    pagerank = nx.pagerank(graph, alpha=0.85, weight="weight")
    communities = nx.community.louvain_communities(graph, weight="weight", seed=seed, resolution=1.0)
    communities = sorted(communities, key=lambda c: (-len(c), sorted(c)[0]))
    community_of = {node: index for index, group in enumerate(communities) for node in group}
    for node in graph:
        metrics[node] = {
            "label": node[0], "name": node[1], "frequency": graph.nodes[node]["frequency"],
            "degree": degree[node], "degree_centrality": centrality[node], "strength": strength[node],
            "closeness": closeness[node], "betweenness": betweenness[node],
            "closeness_weighted": closeness_w[node], "betweenness_weighted": betweenness_w[node],
            "pagerank": pagerank[node], "community": community_of[node],
        }
    return metrics, communities


def top_n(metrics: dict, key: str, n: int = 10) -> list[dict]:
    rows = sorted(metrics.values(), key=lambda r: (-r[key], r["name"]))
    return rows[:n]


def _domain_hint(knowledge, node) -> str:
    domains = Counter()
    for domain in knowledge.entity_domains(*node):
        if knowledge.level_of(domain) == 2:
            domains[domain] += 1
    return domains.most_common(1)[0][0] if domains else ""


def describe_communities(graph: nx.Graph, metrics: dict, communities: list[set], knowledge=None) -> list[dict]:
    rows = []
    for index, group in enumerate(communities):
        members = sorted(group, key=lambda n: -metrics[n]["pagerank"])
        domains = Counter()
        if knowledge is not None:
            for node in group:
                hint = _domain_hint(knowledge, node)
                if hint:
                    domains[hint] += 1
        internal = graph.subgraph(group).size(weight="weight")
        rows.append({
            "community": index, "size": len(group),
            "technologies": sum(1 for n in group if n[0] == "Technology"),
            "skills": sum(1 for n in group if n[0] == "Skill"),
            "internal_weight": internal,
            "dominant_domains": "; ".join(f"{d} ({c})" for d, c in domains.most_common(3)),
            "top_members": "; ".join(n[1] for n in members[:12]),
        })
    return rows


def _co_membership_agreement(a: list[set], b: list[set], nodes) -> float:
    index_a = {n: i for i, g in enumerate(a) for n in g}
    index_b = {n: i for i, g in enumerate(b) for n in g}
    nodes = sorted(nodes)
    agree = total = 0
    for x, y in combinations(nodes, 2):
        total += 1
        agree += (index_a[x] == index_a[y]) == (index_b[x] == index_b[y])
    return agree / total if total else 1.0


def seed_stability(graph: nx.Graph, base: list[set], seeds=range(10)) -> dict:
    counts, agreements = [], []
    for seed in seeds:
        other = nx.community.louvain_communities(graph, weight="weight", seed=seed)
        counts.append(len(other))
        agreements.append(_co_membership_agreement(base, other, graph.nodes))
    return {"seeds": list(seeds), "community_counts": counts,
            "min_pair_agreement": round(min(agreements), 4), "mean_pair_agreement": round(sum(agreements) / len(agreements), 4)}


def _write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def plot_top_metrics(metrics: dict, path: Path, title: str) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(12, 8.5), constrained_layout=True)
    for ax, key in zip(axes.flat, METRICS):
        rows = list(reversed(top_n(metrics, key)))
        names = [f"{r['name']} ({'T' if r['label'] == 'Technology' else 'S'})" for r in rows]
        ax.barh(names, [r[key] for r in rows], color=COMMUNITY_COLORS[0], height=0.62)
        ax.set_title(METRIC_LABEL[key], loc="left", fontsize=11, color=TEXT)
        ax.tick_params(colors=TEXT_MUTED, labelsize=9)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.spines["left"].set_color("#d0d0d0")
        ax.spines["bottom"].set_color("#d0d0d0")
        ax.xaxis.grid(True, color="#ececec", linewidth=0.8)
        ax.set_axisbelow(True)
    fig.suptitle(title + "  ·  T = Technology, S = Skill", x=0.01, ha="left", fontsize=12, color=TEXT)
    fig.savefig(path, dpi=160, facecolor="white")
    plt.close(fig)


def plot_network(graph: nx.Graph, metrics: dict, communities: list[set], path: Path, title: str,
                 top: int = 45, legend_names: dict | None = None) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    keep = [r for r in top_n(metrics, "pagerank", top)]
    nodes = [(r["label"], r["name"]) for r in keep]
    sub = graph.subgraph(nodes)
    # Komponen terpisah didorong jauh oleh spring layout; gambar komponen terbesar saja
    # (komponen lain tetap ada di tabel metrik/komunitas).
    largest = max(nx.connected_components(sub), key=len)
    nodes = [n for n in nodes if n in largest]
    sub = graph.subgraph(nodes)
    layout = nx.spring_layout(sub, weight=None if sub.size() < 150 else "weight", seed=SEED,
                              k=2.2 / max(1, len(nodes)) ** 0.5, iterations=200)
    color = {}
    for node in nodes:
        index = metrics[node]["community"]
        color[node] = COMMUNITY_COLORS[index] if index < len(COMMUNITY_COLORS) else OTHER_COLOR
    # Hanya edge kuartil atas bobot yang digambar agar struktur terbaca (layout tetap memakai semua).
    weights = sorted(d["weight"] for *_, d in sub.edges(data=True))
    cutoff = weights[int(0.75 * (len(weights) - 1))] if weights else 0
    strong = [(a, b) for a, b, d in sub.edges(data=True) if d["weight"] >= cutoff]
    max_weight = weights[-1] if weights else 1
    fig, ax = plt.subplots(figsize=(13, 10), constrained_layout=True)
    nx.draw_networkx_edges(sub, layout, ax=ax, edgelist=strong, edge_color="#9a9a9a",
                           width=[0.4 + 3.0 * sub[a][b]["weight"] / max_weight for a, b in strong],
                           alpha=0.45)
    max_pr = max(metrics[n]["pagerank"] for n in nodes)
    nx.draw_networkx_nodes(sub, layout, ax=ax, nodelist=nodes, node_color=[color[n] for n in nodes],
                           node_size=[120 + 1600 * metrics[n]["pagerank"] / max_pr for n in nodes],
                           edgecolors="white", linewidths=2)
    for node in nodes:
        x, y = layout[node]
        ax.annotate(node[1], (x, y), xytext=(0, 9), textcoords="offset points", ha="center",
                    fontsize=8, color=TEXT)
    handles = [Line2D([0], [0], marker="o", linestyle="", markersize=9, markerfacecolor=c,
                      markeredgecolor="white",
                      label=f"Komunitas {i}" + (f" · {legend_names[i]}" if legend_names and legend_names.get(i) else ""))
               for i, c in enumerate(COMMUNITY_COLORS)
               if i < len(communities)]
    handles.append(Line2D([0], [0], marker="o", linestyle="", markersize=9, markerfacecolor=OTHER_COLOR,
                          markeredgecolor="white", label="Komunitas lain (lihat tabel komunitas)"))
    ax.legend(handles=handles, loc="lower left", frameon=False, fontsize=9)
    ax.set_title(title, loc="left", fontsize=12, color=TEXT)
    ax.axis("off")
    fig.savefig(path, dpi=160, facecolor="white")
    plt.close(fig)


def write_metrics_to_neo4j(metrics: dict) -> int:
    from rsbp.graphdb import database_name, open_driver

    rows = [{"label": m["label"], "name": m["name"], "degree": m["degree"], "closeness": m["closeness"],
             "betweenness": m["betweenness"], "pagerank": m["pagerank"], "community": m["community"]}
            for m in metrics.values()]
    with open_driver() as driver, driver.session(database=database_name()) as session:
        for label in ("Skill", "Technology"):
            batch = [r for r in rows if r["label"] == label]
            session.run(
                f"UNWIND $rows AS row MATCH (n:{label} {{name: row.name}}) "
                "SET n.degree = row.degree, n.closeness = row.closeness, n.betweenness = row.betweenness, "
                "n.pagerank = row.pagerank, n.community = row.community", rows=batch).consume()
    return len(rows)


def run_network(evidence_path: Path = Path("data/processed/evidence.csv"),
                edges_path: Path = Path("data/processed/edges.csv"),
                report_dir: Path = Path("reports/network"), figure_dir: Path = Path("reports/figures"),
                write_neo4j: bool = False) -> dict:
    try:
        from rsbp.taxonomy import load_knowledge
        knowledge = load_knowledge()
    except (ImportError, OSError):
        knowledge = None
    report_dir.mkdir(parents=True, exist_ok=True)
    figure_dir.mkdir(parents=True, exist_ok=True)
    summary, results = {"seed": SEED, "networkx": nx.__version__}, {}
    for name, config in CONFIGS.items():
        graph = build_projection(evidence_path, **config)
        metrics, communities = compute_metrics(graph)
        results[name] = (graph, metrics, communities)
        components = sorted((len(c) for c in nx.connected_components(graph)), reverse=True)
        rows = sorted(metrics.values(), key=lambda r: -r["pagerank"])
        _write_csv(report_dir / f"metrics_{name}.csv", rows)
        top_rows = []
        for key in METRICS:
            for rank, row in enumerate(top_n(metrics, key), start=1):
                top_rows.append({"metric": key, "rank": rank, "label": row["label"], "name": row["name"],
                                 "value": round(row[key], 6), "frequency": row["frequency"]})
        _write_csv(report_dir / f"top10_{name}.csv", top_rows)
        community_rows = describe_communities(graph, metrics, communities, knowledge)
        _write_csv(report_dir / f"communities_{name}.csv", community_rows)
        summary[name] = {
            "nodes": graph.number_of_nodes(), "edges": graph.number_of_edges(),
            "weight_sum": graph.size(weight="weight"), "density": round(nx.density(graph), 4),
            "components": len(components), "largest_component": components[0] if components else 0,
            "isolates": nx.number_of_isolates(graph), "communities": len(communities),
            "modularity": round(nx.community.modularity(graph, communities, weight="weight"), 4),
            "top10": {key: [r["name"] for r in top_n(metrics, key)] for key in METRICS},
        }
        plot_top_metrics(metrics, figure_dir / f"top10_{name}.png",
                         f"Sepuluh entitas teratas per metrik — korpus {name.replace('_', ' ')}")
        plot_network(graph, metrics, communities, figure_dir / f"jaringan_{name}.png",
                     f"Jaringan co-occurrence entitas PageRank tertinggi (komponen terbesar) — korpus {name.replace('_', ' ')} · ukuran = PageRank, garis = 25% pasangan terkuat",
                     legend_names={r["community"]: r["dominant_domains"].split(" (")[0] for r in community_rows})

    full_graph, full_metrics, full_communities = results["gabungan"]
    # Konsistensi dengan edges.csv (sumber import Neo4j).
    expected = {}
    for e in _read(edges_path):
        if e["type"] == "CO_OCCURS_WITH":
            pair = tuple(sorted(((e["start_label"], e["start_name"]), (e["end_label"], e["end_name"]))))
            expected[pair] = int(e["frequency"])
    actual = {tuple(sorted((a, b))): d["weight"] for a, b, d in full_graph.edges(data=True)}
    summary["consistent_with_edges_csv"] = expected == actual
    summary["seed_stability_gabungan"] = seed_stability(full_graph, full_communities)
    summary["top10_overlap_vs_gabungan"] = {
        name: {key: len(set(summary[name]["top10"][key]) & set(summary["gabungan"]["top10"][key]))
               for key in METRICS} for name in CONFIGS if name != "gabungan"}
    if write_neo4j:
        summary["neo4j_nodes_updated"] = write_metrics_to_neo4j(full_metrics)
    (report_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    _write_csv(Path("data/processed/network_metrics.csv"),
               sorted(full_metrics.values(), key=lambda r: -r["pagerank"]))
    return summary

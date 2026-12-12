"""Gambar hasil kueri S1–S5 dan tabel S6 dari cypher/40-visualisasi.cypher, diambil langsung dari Neo4j.

Pengganti screenshot Neo4j Browser/Bloom: kueri dijalankan apa adanya dari berkas Cypher, simpul dan
relasi hasilnya digambar ke reports/figures/neo4j_S*.png, tabel S6 ke reports/network/neo4j_S6_top10.csv.
Jalankan sesudah `rsbp import` dan `rsbp network --write-neo4j`. Butuh NEO4J_PASSWORD.
    python scripts\\visualisasi_neo4j.py
"""

import csv
import os
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D
from neo4j import GraphDatabase
from neo4j.graph import Node, Path as GraphPath, Relationship

# Palet kategorikal tervalidasi (mode terang). Kontras slot terang < 3:1 -> setiap simpul diberi label teks.
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2"]
LABEL_COLOR = {"JobRole": SERIES[0], "Domain": SERIES[1], "Skill": SERIES[2], "Technology": SERIES[3]}
INK, INK_2, EDGE = "#1f1f1f", "#5c5c5c", "#b3b3b3"
TITLES = {
    "S1": "S1. Rantai taksonomi Laravel (ISA*)",
    "S2": "S2. Backend Developer: domain, skill dan teknologi dengan frekuensi >= 26",
    "S3": "S3. Teknologi implisit Data Analyst lewat ISA* (25 jalur pertama)",
    "S4": "S4. Komunitas 0: pasangan co-occurrence dengan bobot >= 20",
    "S5": "S5. Jembatan antarkomunitas: 5 node betweenness tertinggi",
}


def queries(path: Path = Path("cypher/40-visualisasi.cypher")) -> dict:
    blocks, current = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"//\s*(S\d)\.", line)
        if match:
            current = match.group(1); blocks[current] = []
        elif current and not line.startswith("//"):
            blocks[current].append(line)
    return {k: "\n".join(v).strip().rstrip(";") for k, v in blocks.items()}


def collect(records) -> nx.MultiGraph:
    graph = nx.MultiGraph()

    def add_node(node: Node):
        label = next(iter(node.labels))
        graph.add_node(node.element_id, name=node.get("name"), label=label, community=node.get("community"),
                       pagerank=node.get("pagerank") or 0.0)

    def add_rel(rel: Relationship):
        for end in (rel.start_node, rel.end_node):  # simpul ujung relasi bisa tanpa label (tidak di-hydrate)
            if end.labels:
                add_node(end)
        # key = id relasi: jalur ISA* yang tumpang tindih tidak menggandakan relasi yang sama.
        graph.add_edge(rel.start_node.element_id, rel.end_node.element_id, key=rel.element_id, type=rel.type,
                       weight=rel.get("weight") or rel.get("frequency") or 1)

    for record in records:
        for value in record.values():
            if isinstance(value, GraphPath):
                for node in value.nodes: add_node(node)
                for rel in value.relationships: add_rel(rel)
            elif isinstance(value, Relationship):
                add_rel(value)
            elif isinstance(value, Node):
                add_node(value)
    return graph


def _layered(graph: nx.Graph, root) -> dict:
    """Kolom per jarak dari akar (rantai/hierarki ISA): akar di kiri, daun di kanan."""
    depth = nx.single_source_shortest_path_length(graph, root)
    for node in graph:
        graph.nodes[node]["layer"] = depth.get(node, max(depth.values()) + 1)
    return nx.multipartite_layout(graph, subset_key="layer", align="vertical", scale=1.0)


def _rings(graph: nx.Graph, root) -> dict:
    """Peran di pusat, domain di cincin dalam, skill/teknologi di cincin luar (urut label lalu bobot)."""
    import math
    pos = {root: (0.0, 0.0)}
    inner = sorted((n for n in graph if graph.nodes[n]["label"] == "Domain"), key=lambda n: graph.nodes[n]["name"])
    outer = [n for n in graph if n != root and n not in inner]
    weight = {n: max((d["weight"] for *_, d in graph.edges(n, data=True)), default=0) for n in outer}
    outer.sort(key=lambda n: (graph.nodes[n]["label"], -weight[n]))
    for ring, radius, offset in ((inner, 0.42, 0.5), (outer, 1.0, 0.0)):
        for i, n in enumerate(ring):
            angle = 2 * math.pi * (i + offset) / max(1, len(ring))
            pos[n] = (radius * math.cos(angle), radius * math.sin(angle))
    return pos


def _components(graph: nx.Graph) -> dict:
    """Pegas per komponen terhubung, komponen disusun berdampingan dari yang terbesar."""
    pos, x_offset = {}, 0.0
    for nodes in sorted(nx.connected_components(graph), key=len, reverse=True):
        sub = graph.subgraph(nodes)
        width = 2.2 if len(sub) > 2 else 0.6
        local = nx.spring_layout(sub, seed=42, k=2.2 / max(1, len(sub) ** 0.5), iterations=400, scale=width / 2)
        for n, (x, y) in local.items():
            pos[n] = (x + x_offset + width / 2, y)
        x_offset += width + 0.5
    return pos


def draw(graph: nx.MultiGraph, key: str, title: str, out: Path, note: str | None = None) -> None:
    simple = nx.Graph(graph)
    by_community = key in ("S4", "S5")
    roots = [n for n, d in simple.nodes(data=True) if d["label"] == ("Technology" if key == "S1" else "JobRole")]
    if key in ("S1", "S3") and roots:
        pos = _layered(simple, roots[0]); shape = (16, max(4, 0.5 * len(simple)))
    elif key == "S2" and roots:
        pos = _rings(simple, roots[0]); shape = (13, 13)
    else:
        pos = _components(simple); shape = (16, 10)
    fig, ax = plt.subplots(figsize=shape, dpi=150)
    top = max((d["weight"] for *_, d in graph.edges(data=True)), default=1) or 1
    nx.draw_networkx_edges(simple, pos, ax=ax, edge_color=EDGE, alpha=0.9,
                           width=[1.2 if key in ("S1", "S3") else 0.6 + 2.4 * d["weight"] / top
                                  for *_, d in simple.edges(data=True)])
    communities = sorted({d["community"] for _, d in simple.nodes(data=True) if d["community"] is not None})

    def color(d):
        if by_community and d["community"] is not None:
            return SERIES[communities.index(d["community"]) % len(SERIES)]
        return LABEL_COLOR.get(d["label"], "#9c9c9c")

    nodes = list(simple.nodes)
    nx.draw_networkx_nodes(simple, pos, nodelist=nodes, ax=ax,
                           node_color=[color(simple.nodes[n]) for n in nodes],
                           node_size=[160 + 9000 * simple.nodes[n]["pagerank"] if by_community else 260 for n in nodes],
                           edgecolors="white", linewidths=2)
    for n in nodes:
        x, y = pos[n]
        name = simple.nodes[n]["name"]
        if key == "S2" and (x, y) != (0.0, 0.0):  # label menjauh dari pusat
            import math
            angle = math.degrees(math.atan2(y, x)); flip = 90 < abs(angle)
            ax.text(x * 1.06, y * 1.06, name, rotation=angle + (180 if flip else 0), rotation_mode="anchor",
                    ha="right" if flip else "left", va="center", fontsize=8.5, color=INK)
        elif key in ("S1", "S3"):  # di bawah simpul, berlatar putih supaya tidak tertimpa garis
            # jarak dalam poin (bukan satuan data) agar label tidak menutupi simpul pada gambar pendek
            ax.annotate(name, (x, y), xytext=(0, -11), textcoords="offset points", ha="center", va="top",
                        fontsize=8.5, color=INK,
                        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9))
        else:
            ax.text(x, y - 0.06, name, ha="center", va="top", fontsize=8, color=INK,
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.8))
    if by_community:
        handles = [Line2D([], [], marker="o", ls="", color=SERIES[i % len(SERIES)], markersize=9,
                          label=f"komunitas {c}") for i, c in enumerate(communities)]
    else:
        handles = [Line2D([], [], marker="o", ls="", color=LABEL_COLOR[l], markersize=9, label=l)
                   for l in sorted({d["label"] for _, d in simple.nodes(data=True)})]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.0, 1.0), frameon=False, labelcolor=INK)
    note = note or ("ukuran simpul = PageRank, tebal garis = bobot" if by_community
            else "garis = relasi ISA / REQUIRES_DOMAIN" if key in ("S1", "S3") else "tebal garis = frekuensi")
    ax.set_title(f"{title}\n{simple.number_of_nodes()} simpul, {simple.number_of_edges()} relasi; {note}",
                 fontsize=11, color=INK, loc="left")
    ax.margins(0.18 if key == "S2" else 0.08); ax.axis("off")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    with out.with_suffix(".csv").open("w", encoding="utf-8", newline="") as stream:  # tabel pendamping gambar
        writer = csv.writer(stream)
        writer.writerow(["simpul", "label", "komunitas", "pagerank"])
        for n in sorted(nodes, key=lambda n: -simple.nodes[n]["pagerank"]):
            d = simple.nodes[n]; writer.writerow([d["name"], d["label"], d["community"], round(d["pagerank"], 5)])


def main() -> None:
    driver = GraphDatabase.driver(os.environ.get("NEO4J_URI", "bolt://localhost:7687"),
                                  auth=(os.environ.get("NEO4J_USER", "neo4j"), os.environ["NEO4J_PASSWORD"]))
    blocks = queries()
    with driver, driver.session(database=os.environ.get("NEO4J_DATABASE", "neo4j")) as session:
        for key, title in TITLES.items():
            records = list(session.run(blocks[key]))
            if key == "S3":  # S3 mengembalikan r dan d tanpa relasinya; relasi yang dipakai MATCH pertama ikut diambil
                records += list(session.run(
                    "MATCH (r:JobRole {name: 'Data Analyst'})-[q:REQUIRES_DOMAIN]->(d:Domain) RETURN r, d, q"))
            graph = collect(records)
            draw(graph, key, title, Path(f"reports/figures/neo4j_{key}.png"))
            print(f"{key}: {graph.number_of_nodes()} simpul, {graph.number_of_edges()} relasi")
        rows = [dict(r) for r in session.run(blocks["S6"])]
    out = Path("reports/network/neo4j_S6_top10.csv")
    with out.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    print("S6:", ", ".join(r["entitas"] for r in rows))


if __name__ == "__main__":
    main()

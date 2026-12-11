"""Gambar skema semantic network dari Neo4j (pengganti screenshot CALL db.schema.visualization()).

Jumlah node per label dan relasi per (label asal, tipe, label tujuan) diambil langsung dari Neo4j,
lalu digambar ke reports/figures/skema_neo4j.png dan ditabelkan ke reports/skema_neo4j.md.
Butuh environment NEO4J_PASSWORD (NEO4J_URI/NEO4J_USER/NEO4J_DATABASE opsional).
    python scripts\\gambar_skema.py
"""

import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from neo4j import GraphDatabase

# Palet kategorikal tervalidasi (slot 1-4, mode terang). Label teks tetap memakai tinta teks.
COLOR = {"JobRole": "#257de0", "Domain": "#f47230", "Skill": "#00b894", "Technology": "#f2a600"}
INK, INK_2, EDGE = "#1f1f1f", "#5c5c5c", "#8a8a8a"
POS = {"JobRole": (0.12, 0.78), "Skill": (0.12, 0.22), "Technology": (0.62, 0.22), "Domain": (0.62, 0.78)}
BOX_W, BOX_H = 0.22, 0.13


def fetch():
    driver = GraphDatabase.driver(os.environ.get("NEO4J_URI", "bolt://localhost:7687"),
                                  auth=(os.environ.get("NEO4J_USER", "neo4j"), os.environ["NEO4J_PASSWORD"]))
    with driver, driver.session(database=os.environ.get("NEO4J_DATABASE", "neo4j")) as session:
        nodes = {r["l"]: r["n"] for r in session.run("MATCH (n) RETURN labels(n)[0] AS l, count(*) AS n")}
        rels = [(r["a"], r["t"], r["b"], r["n"]) for r in session.run(
            "MATCH (a)-[r]->(b) RETURN labels(a)[0] AS a, type(r) AS t, labels(b)[0] AS b, count(*) AS n "
            "ORDER BY a, t, b")]
        schema = session.run("CALL db.schema.visualization()").single()
        schema_rels = sorted({rel.type for rel in schema["relationships"]})
    return nodes, rels, schema_rels


def _edge_point(src, dst):
    (x0, y0), (x1, y1) = POS[src], POS[dst]
    return (x0, y0), (x1, y1)


def draw(nodes, rels, out: Path):
    fig, ax = plt.subplots(figsize=(10, 6.6), dpi=150)
    ax.set_xlim(-0.05, 1.0); ax.set_ylim(0.0, 1.02); ax.axis("off")
    grouped = {}
    for a, t, b, n in rels:
        grouped.setdefault((a, b), []).append(f"{t} ({n:,})".replace(",", "."))
    for (a, b), labels in grouped.items():
        text = "\n".join(labels)
        if a == b:  # relasi ke label yang sama digambar sebagai busur di sisi kotak
            x, y = POS[a]
            side = -1 if x < 0.4 else 1
            start, end = (x + side * BOX_W / 2, y + 0.03), (x + side * BOX_W / 2, y - 0.03)
            ax.add_patch(FancyArrowPatch(start, end, connectionstyle=f"arc3,rad={-1.8 * side}",
                                         arrowstyle="-|>", mutation_scale=12, color=EDGE, lw=1.4))
            ax.text(x + side * (BOX_W / 2 + 0.09), y, text, ha="left" if side > 0 else "right", va="center",
                    fontsize=8.5, color=INK_2)
            continue
        (x0, y0), (x1, y1) = _edge_point(a, b)
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=14, color=EDGE,
                                     lw=1.4, shrinkA=38, shrinkB=38))
        # Dua garis diagonal bersilangan di tengah; labelnya digeser ke 72% panjang garis.
        t = 0.72 if (x0 != x1 and y0 != y1) else 0.5
        mx, my = x0 + t * (x1 - x0), y0 + t * (y1 - y0)
        ax.text(mx, my + (0.035 if y0 == y1 else 0), text, ha="center", va="center", fontsize=8.5, color=INK_2,
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"))
    for label, (x, y) in POS.items():
        ax.add_patch(FancyBboxPatch((x - BOX_W / 2, y - BOX_H / 2), BOX_W, BOX_H,
                                    boxstyle="round,pad=0.01,rounding_size=0.02", fc=COLOR[label], ec="white", lw=2))
        ax.text(x, y + 0.018, label, ha="center", va="center", fontsize=11, weight="bold", color=INK)
        ax.text(x, y - 0.03, f"{nodes.get(label, 0):,} node".replace(",", "."), ha="center", va="center",
                fontsize=9, color=INK)
    ax.set_title("Skema semantic network di Neo4j (label simpul dan tipe relasi, dengan jumlahnya)",
                 fontsize=11, color=INK, loc="left")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main() -> None:
    nodes, rels, schema_rels = fetch()
    draw(nodes, rels, Path("reports/figures/skema_neo4j.png"))
    lines = ["| Label | Node |", "| --- | ---: |"] + [f"| {k} | {v:,} |".replace(",", ".") for k, v in sorted(nodes.items())]
    lines += ["", "| Asal | Relasi | Tujuan | Jumlah |", "| --- | --- | --- | ---: |"]
    lines += [f"| {a} | `{t}` | {b} | {n:,} |".replace(",", ".") for a, t, b, n in rels]
    lines += ["", "Tipe relasi menurut `db.schema.visualization()`: " + ", ".join(f"`{t}`" for t in schema_rels)]
    Path("reports/skema_neo4j.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

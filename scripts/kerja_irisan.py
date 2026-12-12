"""Tahap inferencing dan explanation per irisan pembagian v2: hasil aturan, penjelasan, gambar, sentralitas.

Untuk setiap irisan menulis docs/laporan/irisan/<n>-<anggota>.md dan gambar jalur penjelasan dari
Neo4j di docs/laporan/gambar/irisan/. Aturan dihitung dengan cermin Python (identik dengan Neo4j,
diperiksa oleh `rsbp infer` dan scripts/cek_kueri_penjelasan.py); gambar diambil dari Neo4j.
Jalankan sesudah `rsbp import` dan `rsbp network --write-neo4j`. Butuh NEO4J_PASSWORD.
    .venv\\Scripts\\python.exe scripts\\kerja_irisan.py
"""

import csv
import os
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from visualisasi_neo4j import collect, draw  # noqa: E402

from rsbp.explain import Explainer, RULES  # noqa: E402
from rsbp.inference import load_queries, role_parameters  # noqa: E402
from rsbp.taxonomy import load_knowledge  # noqa: E402

IRISAN = [
    ("Agil", "Data & Bisnis", ["Data Analyst", "Business Analyst", "Project Manager", "Data Annotator"],
     ["Data Analytics", "Business Analysis", "Project Management", "Professional Skills", "Office Tool"], "R3"),
    ("Andie", "Web & Desain", ["Backend Developer", "Frontend Developer", "Full Stack Developer", "Web Developer",
                               "UI/UX Designer"], ["Backend", "Frontend", "UI/UX Design"], "R1"),
    ("Pradipta", "Data Engineering & AI", ["Data Engineer", "Data Scientist", "AI/ML Engineer", "Database Administrator"],
     ["Data Engineering", "Machine Learning & AI", "Database"], "R5"),
    ("Hisyam", "Infrastruktur & Keamanan", ["DevOps Engineer", "Cloud Engineer", "Security Engineer",
                                            "Network & System Administrator", "IT Support Specialist"],
     ["DevOps", "Cloud Computing", "Networking & System Administration", "Cybersecurity", "IT Support"], "R2"),
    ("Maulana", "Rekayasa PL & Enterprise", ["Software Engineer", "Mobile Developer", "QA Engineer", "ERP Developer",
                                             "IT Consultant"],
     ["Programming Language", "Mobile Development", "Quality Assurance", "Enterprise Systems",
      "Software Development"], "R4"),
]
# Tinjauan manual atas keluaran 12 Des 2026 (dibaca dari tabel, penjelasan, dan kalimat bukti di bawah).
MANUAL = {
    "Agil": [
        "Data Analyst: pelengkap NPMI (Matplotlib, Google Sheets, Metabase, SAS, Looker) sesuai peran; dengan bobot "
        "mentah pelengkap teratasnya Pengembangan Perangkat Lunak, JavaScript, dan Java.",
        "Project Manager: Kecerdasan Buatan masuk skill inti (7 dari 68 entri) karena beberapa lowongan PM untuk "
        "proyek AI. Ini ciri korpus, bukan kebutuhan umum PM.",
        "Business Analyst: Sistem ERP masuk skill inti (6 entri) dari BA di proyek implementasi ERP; wajar untuk korpus ini.",
        "Data Annotator: 16 entri dan nol teknologi eksplisit; semua pelengkapnya dari satu pemicu. Kesimpulan peran ini "
        "tidak stabil dan sebaiknya dilaporkan sebagai indikasi saja.",
        "Justifikasi lemah: kalimat \"annotation drives ai's capabilities\" adalah deskripsi perusahaan, bukan syarat kerja.",
    ],
    "Andie": [
        "Efek AJAX (sudah diperbaiki): dengan jumlah lift, AJAX (21 entri) menjadi pelengkap nomor satu di Backend, "
        "Frontend, Full Stack, dan Web Developer karena daftar tag panjang menghitung entri yang sama untuk 19 pemicu. "
        "Dengan NPMI lima pemicu terkuat AJAX turun ke #2 (Frontend), #3 (Web), #4 (Full Stack), dan #8 (Backend); "
        "tetap ada karena memang relevan untuk pengembangan web.",
        "UI/UX Designer: JavaScript, HTML, CSS, WordPress, dan Microsoft Office lemah sebagai pelengkap desainer; Canva "
        "yang relevan ada di peringkat 6. Penyebabnya co-occurrence dihitung untuk seluruh korpus (batasan desain R4).",
        "Frontend Developer: Perancangan UI/UX sebagai skill inti (41 entri) wajar.",
        "R1: semua teknologi multi-induk mewarisi setiap leluhurnya, dan kasus negatif lolos (T33–T39).",
    ],
    "Pradipta": [
        "Pelengkap Data Engineer (Redshift, Hive, Kafka, Power BI, dbt) dan AI/ML Engineer (Keras, OpenAI API, Spark, "
        "Hadoop, R) sesuai peran.",
        "Database Administrator: Redis dan Jenkins sebagai pelengkap lemah (dengan jumlah lift: Struts dan Jenkins). "
        "Peran ini hanya 54 entri, sehingga beberapa lowongan dengan daftar tag panjang bisa mendominasi.",
        "Data Scientist: pelengkap Microsoft Excel, Looker Studio, Looker, dan SAS menunjukkan tumpang tindih dengan Data Analyst.",
        "R5: 116 dari 119 perubahan peran berasal dari pola judul baru; tidak ada entri split test yang berubah peran.",
    ],
    "Hisyam": [
        "IT Support Specialist: pelengkap JavaScript, jQuery, PHP, Laravel, dan Bootstrap tidak relevan. Co-occurrence "
        "dihitung untuk seluruh korpus, bukan per peran: Troubleshooting dan Instalasi Perangkat juga muncul di daftar "
        "tag lowongan web. Ini batasan desain R4.",
        "Security Engineer: Analisis Data masuk skill inti (10 entri) dari frasa seperti analisis log di lowongan SOC; meragukan.",
        "Cloud Engineer: 17 entri; pelengkap Kubernetes, Docker, Containerization, dan BigQuery relevan (dengan jumlah "
        "lift: Redshift, BigQuery, dan Kinesis, layanan data cloud yang hanya relevan sebagian).",
        "R2: kandidat jauh melebihi eksplisit di Security dan Cloud Engineer karena domainnya lebar. Laporan wajib menyebut "
        "kandidat sebagai kandidat; kueri uji T40–T43 menjaga hal ini.",
    ],
    "Maulana": [
        "IT Consultant: profilnya bergeser ke data/AI (skill inti Analisis Data dan Kecerdasan Buatan) karena pola judul "
        "baru \"solutions architect\" memindahkan 31 entri. Perlu disebut di laporan.",
        "ERP Developer: dengan jumlah lift pelengkap teratasnya Phabricator dari satu lowongan; dengan NPMI lima pemicu "
        "terkuat Phabricator hilang, diganti jQuery, MySQL, CodeIgniter, Bootstrap, dan React (pelengkap web umum).",
        "Mobile Developer: Objective-C tetap pelengkap teratas dan sesuai; jQuery, Bootstrap, dan Sass lebih cocok untuk "
        "web (co-occurrence global).",
        "R4: skor kini jumlah NPMI lima pemicu terkuat (perbaikan efek AJAX). Neo4j dan cermin Python identik untuk "
        "1150 baris pelengkap; 113/113 kueri uji lolos.",
        "Software Engineer: tiga dari lima skill inti adalah soft skill; wajar untuk lowongan berjudul umum.",
        "Justifikasi lemah: bidang studi pada syarat pendidikan (\"degree in ... software engineering\") terbaca sebagai "
        "skill, pola yang sama dengan tinjauan evidence.",
    ],
}
SMALL_ROLE = 60          # di bawah ini kesimpulan per peran rawan berubah oleh beberapa entri
HUB_DEGREE = 0.5         # degree centrality di atas ini = hub (terhubung ke > separuh simpul)
OUT = Path("docs/laporan/irisan")
FIG = Path("docs/laporan/gambar/irisan")


def num(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",")


def cell(text) -> str:
    return str(text).replace("|", "\\|").replace("[[", "**").replace("]]", "**").replace("\n", " ")


def slug(text: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in text.lower()).strip("-").replace("--", "-")


class Kerja:
    def __init__(self):
        self.x = Explainer()
        self.g = self.x.graph
        self.k = load_knowledge()
        self.roles = sorted(n for (l, n) in self.g.nodes if l == "JobRole" and self.g.role_entries(n))
        with open("data/processed/network_metrics.csv", encoding="utf-8") as stream:
            self.metrics = {(r["label"], r["name"]): r for r in csv.DictReader(stream)}
        self.hubs = {k[1] for k, r in self.metrics.items() if float(r["degree_centrality"]) > HUB_DEGREE}
        methods = Counter()
        for row in self.x.predictions.values():
            methods[(row["role"], row["role_method"])] += 1
        self.methods = methods

    def facts(self, role: str) -> dict:
        p = role_parameters(self.g, role)
        imp = self.g.implicit_technology(role)
        return {"p": p, "entri": self.g.role_entries(role), "core": self.g.core_skill(**p),
                "eks": [r for r in imp if r["status"] == "eksplisit"],
                "kan": [r for r in imp if r["status"] == "kandidat"],
                "comp": self.g.complementary(**p), "skills": self.g.top_skills(role)}

    def owned(self, domains: list[str]) -> list[tuple[str, str]]:
        found = []
        for (label, name) in self.metrics:
            if set(self.k.entity_domains(label, name)) & set(domains):
                found.append((label, name))
        return found

    def picks(self, role: str, f: dict) -> list[tuple[str, str]]:
        core = {r["skill"] for r in f["core"]}
        chosen = []
        if f["eks"]:
            chosen.append(("R2 teknologi eksplisit", f["eks"][0]["teknologi"]))
        if f["core"]:
            chosen.append(("R3 skill inti", f["core"][0]["skill"]))
        if f["comp"]:
            chosen.append(("R4 pelengkap", f["comp"][0]["rekomendasi"]))
        skills = sorted(((int(e["frequency"]), end[1]) for end, e in self.g._role_edges(role, "REQUIRES_SKILL")),
                        key=lambda t: (-t[0], t[1]))
        below = [name for _, name in skills if name not in core]   # skill tersering yang belum lolos ambang
        if below:
            chosen.append(("Negatif: mengapa bukan skill inti", below[0]))
        if f["kan"]:
            chosen.append(("Negatif: kandidat, bukan kebutuhan pasti", f["kan"][0]["teknologi"]))
        seen, result = set(), []
        for kind, name in chosen:
            if name not in seen:
                seen.add(name); result.append((kind, name))
        return result

    def flags(self, role: str, f: dict) -> list[str]:
        out = []
        if f["entri"] < SMALL_ROLE:
            out.append(f"Hanya {f['entri']} entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.")
        prof = [r["skill"] for r in f["core"] if "Professional Skills" in self.k.entity_domains("Skill", r["skill"])]
        if f["core"] and len(prof) * 2 > len(f["core"]):
            out.append(f"Lebih dari separuh skill inti adalah soft skill ({', '.join(prof)}).")
        hub = [r["rekomendasi"] for r in f["comp"][:5] if r["rekomendasi"] in self.hubs]
        if hub:
            out.append(f"Pelengkap lima besar yang berupa hub (degree centrality > {num(HUB_DEGREE)}): {', '.join(hub)}.")
        rare = [r["rekomendasi"] for r in f["comp"][:5] if r["jumlah_pemicu"] == 1]
        if rare:
            out.append(f"Pelengkap lima besar dari satu pemicu saja (asosiasi kuat tetapi dukungan sempit): {', '.join(rare)}.")
        if f["kan"] and len(f["kan"]) > 3 * max(1, len(f["eks"])):
            out.append(f"Kandidat ({len(f['kan'])}) jauh melebihi teknologi eksplisit ({len(f['eks'])}); "
                       "domain peran lebar dibanding buktinya.")
        if not f["core"]:
            out.append("Tidak ada skill inti.")
        return out


def explanation_block(kerja: Kerja, role: str, kind: str, entity: str, add) -> list[str]:
    result = kerja.x.explain(role, entity, max_evidence=2)
    add(f"**{kind}: {entity}** (`rsbp explain --role \"{role}\" --entity \"{entity}\" --teks`)")
    add("")
    add("| Aturan | Hasil | Penjelasan |")
    add("|---|:---:|---|")
    for c in result["kesimpulan"]:
        if c["aturan"].startswith("R5"):
            continue  # penetapan peran sudah di ringkasan peran
        add(f"| {c['aturan']} | {'✓' if c['hasil'] else '✗'} | {cell(c['alasan'])} |")
    add("")
    if result["bukti"]:
        for b in result["bukti"]:
            add(f"- `{b['entry_id']}` ({b['sumber']}, {b['korpus']}): “{cell(b['kalimat'])}”")
    else:
        add(f"- Tidak ada kalimat non-test yang menyebut {entity} pada entri {role}; justifikasinya rantai dan angka.")
    add("")
    return result["bukti"]


def own_rule_table(kerja: Kerja, rule: str, add) -> None:
    if rule == "R1":
        add("| Peran | Domain yang dibutuhkan | Teknologi yang mewarisi domain itu (ISA*) |")
        add("|---|---|---:|")
        for r in kerja.roles:
            doms = sorted(e[1] for e, _ in kerja.g._role_edges(r, "REQUIRES_DOMAIN"))
            add(f"| {r} | {', '.join(doms)} | {len(kerja.g.implicit_technology(r))} |")
    elif rule == "R2":
        add("| Peran | Eksplisit | Kandidat | Eksplisit teratas (bukti) |")
        add("|---|---:|---:|---|")
        for r in kerja.roles:
            f = kerja.facts(r)
            add(f"| {r} | {len(f['eks'])} | {len(f['kan'])} | "
                + ", ".join(f"{t['teknologi']} ({t['bukti_eksplisit']})" for t in f["eks"][:3]) + " |")
    elif rule == "R3":
        add("| Peran | Entri | Ambang (frekuensi; proporsi) | Skill inti |")
        add("|---|---:|---|---|")
        for r in kerja.roles:
            f = kerja.facts(r)
            add(f"| {r} | {f['entri']} | ≥ {f['p']['min_frequency']}; ≥ {num(100 * f['p']['min_share'], 0)}% | "
                + ", ".join(f"{s['skill']} ({s['frekuensi']})" for s in f["core"]) + " |")
    elif rule == "R4":
        add("| Peran | Lima pelengkap teratas (jumlah NPMI) |")
        add("|---|---|")
        for r in kerja.roles:
            f = kerja.facts(r)
            add(f"| {r} | " + ", ".join(f"{c['rekomendasi']} ({num(c['skor'])})" for c in f["comp"][:5]) + " |")
    elif rule == "R5":
        add("| Peran | Entri | Judul | Sebutan di kalimat | Domain dominan |")
        add("|---|---:|---:|---:|---:|")
        for r in kerja.roles:
            m = {k: kerja.methods[(r, k)] for k in ("title", "text_explicit", "dominant_domain")}
            add(f"| {r} | {kerja.g.role_entries(r)} | {m['title']} | {m['text_explicit']} | {m['dominant_domain']} |")
        add(f"| Unknown | {sum(v for (r, _), v in kerja.methods.items() if r == 'Unknown')} | – | – | – |")
    add("")


def figures(kerja: Kerja, session, role: str, f: dict) -> list[tuple[str, str, Path]]:
    queries = load_queries(Path("cypher/50-penjelasan.cypher"))
    p = {k: v for k, v in f["p"].items()}
    made = []
    plan = [("teknologi", "graf_penjelasan_teknologi", f["eks"][0]["teknologi"] if f["eks"] else None,
             "jalur R1+R2: peran → domain ← ISA* ← teknologi, dengan USES_TECH bila eksplisit",
             "garis = REQUIRES_DOMAIN, ISA, dan USES_TECH"),
            ("skill", "graf_penjelasan_skill", f["core"][0]["skill"] if f["core"] else None,
             "jalur R3: peran → skill inti → domain (PART_OF)", "garis = REQUIRES_SKILL, PART_OF, dan ISA"),
            ("pelengkap", "graf_penjelasan_pelengkap", f["comp"][0]["rekomendasi"] if f["comp"] else None,
             "jalur R4: lima kebutuhan kuat peran (NPMI tertinggi) yang membentuk skor pelengkap",
             "kiri ke tengah = REQUIRES_SKILL/USES_TECH, tengah ke kanan = CO_OCCURS_WITH")]
    for kind, query, entity, caption, note in plan:
        if not entity:
            continue
        records = list(session.run(queries[query], **p, entity=entity))
        graph = collect(records)
        if not graph.number_of_nodes():
            continue
        out = FIG / f"{slug(role)}-{kind}.png"
        draw(graph, "S3", f"{role} · {entity}: {caption}", out, note)
        made.append((kind, entity, out))
    return made


def main() -> None:
    from neo4j import GraphDatabase

    kerja = Kerja()
    OUT.mkdir(parents=True, exist_ok=True)
    driver = GraphDatabase.driver(os.environ.get("NEO4J_URI", "bolt://localhost:7687"),
                                  auth=(os.environ.get("NEO4J_USER", "neo4j"), os.environ["NEO4J_PASSWORD"]))
    summary = []
    with driver, driver.session(database=os.environ.get("NEO4J_DATABASE", "neo4j")) as session:
        for number, (who, name, roles, domains, rule) in enumerate(IRISAN, 1):
            L = []; add = L.append
            add(f"# Irisan {name} ({who}): inferencing dan explanation")
            add("")
            add(f"Peran: {', '.join(roles)}. Domain milik: {', '.join(domains)}. Aturan milik: {RULES[rule]}.")
            add("Dibangkitkan oleh `scripts/kerja_irisan.py` dari kamus beku v2 (impor Neo4j `75bd87253a232b1d`).")
            add("Aturan dihitung dengan cermin Python yang identik dengan Neo4j (`rsbp infer`: 113/113, 0 beda).")
            add("")
            add("## 1. Semua aturan untuk peran irisan")
            add("")
            add("| Peran | Entri | Skill inti (frekuensi) | Teknologi eksplisit teratas (bukti) | Eksplisit / kandidat | Pelengkap teratas (NPMI) |")
            add("|---|---:|---|---|:---:|---|")
            facts, all_flags = {}, {}
            for role in roles:
                f = facts[role] = kerja.facts(role)
                add(f"| {role} | {f['entri']} | " + ", ".join(f"{s['skill']} ({s['frekuensi']})" for s in f["core"])
                    + " | " + ", ".join(f"{t['teknologi']} ({t['bukti_eksplisit']})" for t in f["eks"][:5])
                    + f" | {len(f['eks'])} / {len(f['kan'])} | "
                    + ", ".join(f"{c['rekomendasi']} ({num(c['skor'])})" for c in f["comp"][:5]) + " |")
                all_flags[role] = kerja.flags(role, f)
            add("")
            add(f"## 2. Aturan milik irisan untuk semua peran: {RULES[rule]}")
            add("")
            own_rule_table(kerja, rule, add)
            add("## 3. Kesimpulan yang ditandai janggal")
            add("")
            add(f"Pemeriksaan otomatis: peran kecil (< {SMALL_ROLE} entri), skill inti didominasi soft skill, pelengkap")
            add(f"berupa hub (degree centrality > {num(HUB_DEGREE)}), pelengkap dari satu pemicu, dan kandidat > 3× eksplisit.")
            add("")
            flagged = 0
            for role in roles:
                for text in all_flags[role]:
                    add(f"- **{role}**: {text}"); flagged += 1
            if not flagged:
                add("- Tidak ada.")
            add("")
            add("Tinjauan manual:")
            add("")
            for note in MANUAL[who]:
                add(f"- {note}")
            add("")
            add("## 4. Penjelasan per peran")
            add("")
            add("Untuk setiap peran: ringkasan (R5 penetapan peran) dan penjelasan beberapa entitas dengan aturan")
            add("berbeda, termasuk kesimpulan negatif (mengapa *bukan*). Kalimat split test tidak ditampilkan.")
            add("")
            no_evidence = []
            for role in roles:
                f = facts[role]
                r5 = next(c for c in kerja.x.explain(role)["kesimpulan"] if c["aturan"].startswith("R5"))
                add(f"### {role}")
                add("")
                add(f"`rsbp explain --role \"{role}\" --teks` · {cell(r5['alasan'])}")
                add("")
                for kind, entity in kerja.picks(role, f):
                    bukti = explanation_block(kerja, role, kind, entity, add)
                    if not bukti and not kind.startswith("Negatif"):
                        no_evidence.append(f"{role} · {entity}")
            add("## 5. Gambar jalur penjelasan (Neo4j)")
            add("")
            lead = max(roles, key=lambda r: facts[r]["entri"])
            add(f"Peran terbesar irisan ini, **{lead}**, dengan kueri `graf_penjelasan_*` dari `cypher/50-penjelasan.cypher`")
            add("(parameter sama dengan tabel di atas). Tabel pendamping tiap gambar ada di berkas `.csv` dengan nama sama.")
            add("")
            for kind, entity, out in figures(kerja, session, lead, facts[lead]):
                add(f"![{lead} · {entity} ({kind})](../gambar/irisan/{out.name})")
                add("")
            add("## 6. Posisi entitas irisan di jaringan (centrality dan komunitas)")
            add("")
            owned = kerja.owned(domains)
            rows = sorted(owned, key=lambda k: -float(kerja.metrics[k]["pagerank"]))
            com = Counter(kerja.metrics[k]["community"] for k in owned)
            total_nodes = len(kerja.metrics)
            add(f"{len(owned)} dari {total_nodes} entitas jaringan berada di domain milik irisan ini. Sebaran komunitasnya:")
            add(", ".join(f"komunitas {c}: {n}" for c, n in sorted(com.items(), key=lambda t: -t[1])) + ".")
            add("")
            add("| Entitas | Label | Frekuensi | Degree centrality | Betweenness | PageRank | Komunitas |")
            add("|---|---|---:|---:|---:|---:|---:|")
            for key in rows[:10]:
                m = kerja.metrics[key]
                add(f"| {key[1]} | {key[0]} | {m['frequency']} | {num(float(m['degree_centrality']), 3)} | "
                    f"{num(float(m['betweenness']), 4)} | {num(float(m['pagerank']), 4)} | {m['community']} |")
            add("")
            main_com = com.most_common(1)[0] if com else ("-", 0)
            add(f"Tafsir: entitas irisan paling banyak berada di komunitas {main_com[0]} ({main_com[1]} dari {len(owned)}). "
                + (f"Entitas dengan PageRank tertinggi adalah {rows[0][1]}; " if rows else "")
                + "entitas dengan betweenness tinggi menjadi jembatan ke komunitas lain, sedangkan entitas berfrekuensi "
                "tinggi tetapi berbetweenness rendah adalah kebutuhan inti yang terkumpul di satu komunitas.")
            add("")
            if no_evidence:
                add("## 7. Catatan justifikasi")
                add("")
                add("Kesimpulan positif tanpa kalimat bukti non-test (justifikasinya hanya angka/rantai): " + "; ".join(no_evidence) + ".")
                add("")
            path = OUT / f"{number}-{who.lower()}.md"
            path.write_text("\n".join(L) + "\n", encoding="utf-8")
            summary.append((who, flagged, len(no_evidence), path))
    for who, flagged, empty, path in summary:
        print(f"{who}: {flagged} tanda janggal, {empty} kesimpulan positif tanpa kalimat -> {path}")


if __name__ == "__main__":
    main()

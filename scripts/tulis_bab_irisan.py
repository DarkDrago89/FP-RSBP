"""Draf subbab laporan per irisan (pembagian v2): profil peran, aturan milik, tanggung jawab lintas.

Angka diambil dari basis pengetahuan beku v2, kueri uji, dan ringkasan jaringan; uraian aturan ditulis
tangan di bawah. Keluaran: docs/laporan/bab-irisan-<anggota>.md. Jalankan sesudah `rsbp infer` dan
`rsbp network` (membaca reports/network/summary.json).
    .venv\\Scripts\\python.exe scripts\\tulis_bab_irisan.py
"""

import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kerja_irisan import IRISAN, Kerja  # noqa: E402

from rsbp.inference import evaluate_tests, load_tests  # noqa: E402
from rsbp.taxonomy import load_knowledge  # noqa: E402


def ribu(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def num(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",")


def daftar(items: list[str]) -> str:
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " dan " + items[-1]


RULE_TEXT = {
    "R3": {
        "judul": "R3 Skill inti",
        "representasi": (
            "Skill inti adalah skill yang frekuensi `REQUIRES_SKILL`-nya mencapai ambang absolut **dan** "
            "proporsinya terhadap jumlah entri peran mencapai ambang relatif (kueri `core_skill` di "
            "`cypher/10-inferensi.cypher`). Ambang dihitung per peran oleh `core_skill_threshold()`: frekuensi "
            "minimal = kuartil atas frekuensi skill peran itu, tetapi tidak kurang dari 3, dan proporsi minimal 5%."),
        "alasan": (
            "Uji sensitivitas (`docs/review/tinjauan-aturan-inferensi.md`) menunjukkan kuartil 0,70 dan 0,75 "
            "memberi skill inti yang identik untuk ke-23 peran (131 skill), sehingga ambang berada di wilayah "
            "stabil. Kuartil 0,80 memotong peran yang distribusinya datar (DevOps 13 → 7). Pada peran besar, "
            "proporsi yang menentukan (4% → 162, 6% → 106 skill). Batas minimal 5 membuang skill yang jelas "
            "inti pada peran kecil (Security Engineer tinggal 2)."),
        "uji": ["T22", "T23", "T24", "T25", "T26", "T27", "T28", "T45", "T48", "T50", "T52", "T53", "T56", "T57",
                "T61", "T64", "T66", "T68", "T70", "T72", "T75", "T78", "T81", "T84", "T87", "T90", "T93", "T94",
                "T96", "T99", "T103", "T105", "T108"],
        "contoh": ("Data Analyst", "Visualisasi Data", "Data Analyst", "Debugging"),
    },
    "R1": {
        "judul": "R1 Pewarisan domain",
        "representasi": (
            "Teknologi mewarisi semua domain leluhurnya lewat `ISA*` (kueri `domain_inheritance`), dan skill lewat "
            "`PART_OF` lalu `ISA*`. Taksonomi bersifat DAG: teknologi multi-induk seperti Kotlin, Firebase, dan "
            "Splunk punya lebih dari satu jalur, dan semuanya dilaporkan."),
        "alasan": (
            "Gerbang `rsbp check-taxonomy` memastikan 0 siklus ISA dan 0 nama ganda antarlabel sebelum impor, "
            "karena siklus membuat `ISA*` tidak terbatas dan nama ganda membuat alias ambigu."),
        "uji": ["T01", "T02", "T03", "T04", "T05", "T06", "T07", "T08", "T09", "T33", "T34", "T35", "T36", "T37",
                "T38", "T39"],
        "contoh": ("Backend Developer", "Laravel", "Mobile Developer", "Kotlin"),
    },
    "R5": {
        "judul": "R5 Penetapan JobRole",
        "representasi": (
            "Peran ditetapkan per entri secara berurutan: pola judul lowongan (prioritas peran lalu pola terpanjang), "
            "sebutan peran eksplisit di kalimat (harus memuat kata benda peran), domain dominan dari entitas yang "
            "ditemukan, dan Unknown bila bukti tidak cukup atau domain dominan seri. Peran adalah hasil aturan, "
            "bukan ground truth."),
        "alasan": (
            "Tinjauan judul Unknown menambah enam pola (mis. `data architect`, `solutions architect`, typo `data analist`). "
            "Kasus negatif diuji: judul non-TI seperti \"Admin Gudang\" dan \"Data Protection Officer\" tetap Unknown."),
        "uji": [],
        "contoh": ("Data Engineer", None, "Database Administrator", None),
    },
    "R2": {
        "judul": "R2 Teknologi implisit",
        "representasi": (
            "Teknologi yang berada di bawah domain yang dibutuhkan peran (`REQUIRES_DOMAIN` ← `ISA*`) disimpulkan "
            "terkait peran itu (kueri `implicit_technology`). Statusnya **eksplisit** bila pernah disebut bersama "
            "peran (`USES_TECH`), atau **kandidat** bila hanya dari taksonomi."),
        "alasan": (
            "Kandidat tidak dibatasi jumlahnya di aturan karena aturan ini memang menghasilkan *ruang* teknologi "
            "domain. Batasnya ada di pelaporan: kandidat tidak pernah disebut kebutuhan pasti. Kueri uji kini bisa "
            "mengharapkan status (`eksplisit`/`kandidat`), sehingga kandidat yang lolos sebagai kebutuhan akan gagal."),
        "uji": ["T10", "T11", "T12", "T13", "T14", "T15", "T16", "T17", "T18", "T19", "T20", "T21", "T40", "T41",
                "T42", "T43", "T44", "T46", "T47", "T49"],
        "contoh": ("DevOps Engineer", "Docker", "DevOps Engineer", "Mercurial"),
    },
    "R4": {
        "judul": "R4 Skill pelengkap",
        "representasi": (
            "Calon pelengkap adalah entitas yang `CO_OCCURS_WITH` (bobot ≥ 3) dengan kebutuhan kuat peran tetapi "
            "belum menjadi kebutuhan kuat itu sendiri. Skornya jumlah **NPMI** (*normalized pointwise mutual "
            "information*) terhadap **lima pemicu terkuat**, yaitu persis pemicu yang ditampilkan sebagai alasan: "
            "`NPMI = ln(lift)/ln(N/w)`, dengan `lift = w·N/(f_x·f_y)` dan N jumlah entri dalam cakupan (parameter "
            "`$total_entries`). Nilai per pemicu berada di [−1, 1]."),
        "alasan": (
            "Dengan bobot mentah, skill generik (hub) seperti Analisis Data dan Pengembangan Perangkat Lunak menjadi "
            "pelengkap teratas di banyak peran. Jumlah lift menghilangkan hub, tetapi memihak entitas langka yang ikut "
            "di daftar tag panjang: AJAX (21 entri) menjadi pelengkap nomor satu di empat peran web karena entri yang "
            "sama terhitung ulang untuk 19 pemicu (efek AJAX). NPMI membagi ln(lift) dengan ln(N/w), sehingga pasangan "
            "dengan sedikit entri bersama tidak mendominasi. Menjumlahkan semua pemicu ganti memihak dukungan luas "
            "(Objective-C turun ke #30 untuk Mobile Developer), maka hanya lima pemicu terkuat yang dijumlahkan; angka "
            "lima sama dengan jumlah alasan yang memang ditampilkan, sehingga skor bisa diperiksa dengan tangan. "
            "Hasilnya: AJAX tidak lagi nomor satu di peran mana pun, tetapi tetap pelengkap peran web. Perbandingan "
            "delapan cara penilaian ada di `docs/review/tinjauan-aturan-inferensi.md`. Batasan yang tersisa: "
            "co-occurrence dihitung untuk seluruh korpus, bukan per peran (IT Support Specialist dan UI/UX Designer "
            "mendapat pelengkap web)."),
        "uji": ["T29", "T30", "T111", "T112", "T113"],
        "contoh": ("Data Analyst", "Matplotlib", "Backend Developer", "Analisis Data"),
    },
}

LINTAS = {
    "Agil": ("Koordinator evaluasi", [
        "Split evaluasi beku: 100 entri (60 dev, 40 test) di `data/annotation/split.csv`; tidak dibuat ulang dan "
        "tidak dipakai untuk menyetel kamus atau ambang.",
        "Anotasi silang: 5 blok × 20 entri; blok k dianotasi anggota k (A) dan k+1 (B), sehingga setiap anggota "
        "mengisi 40 entri (`scripts/anotasi_silang.py bagi/gabung`).",
        "Kesepakatan (`eval-agreement`) dan adjudikasi: semua perbedaan A dan B diputuskan bersama, tidak ada yang "
        "diputuskan otomatis (`resolve_conflict`).",
        "Skor (`eval-score`): precision/recall/F1 per jenis entitas, micro-average, per korpus (primer/tambahan), "
        "dan interval kepercayaan bootstrap 95% (1000 ulangan, seed 42, resampling per entri). Tabel bab dibuat "
        "`eval-tables`. **Status: menunggu lembar anotasi silang dari kelima anggota**; angka skor belum ada dan "
        "tidak boleh ditulis sebelum anotasi selesai.",
    ]),
    "Andie": ("Gerbang `check-taxonomy`", [
        "Dijalankan setiap kali kamus berubah dan sebelum impor. Hasil kamus beku v2: {domains} domain, "
        "{tech} teknologi, {skill} skill, {roles} peran, {aliases} alias, {isa} relasi ISA, 0 siklus, dan 0 nama "
        "ganda antarlabel.",
        "Bentrok alias tertangkap gerbang ini saat perubahan v2: `antivirus` sudah alias Keamanan Informasi, "
        "sehingga teknologi Antivirus batal ditambah.",
    ]),
    "Pradipta": ("Pembekuan kamus dan ekstraksi", [
        "Kamus dibekukan setelah perubahan v2 (`scripts/perubahan_kamus_irisan.py`, idempoten). Versi impor Neo4j "
        "yang sesuai adalah `75bd87253a232b1d`.",
        "Cakupan ekstraksi: {cov_all}% entri tanpa entitas (primer {cov_prim}%), {unk} entri Unknown "
        "({unk_prim} di korpus primer). Urutan baris `edges.csv` deterministik, sehingga data yang sama selalu "
        "menghasilkan versi impor yang sama.",
    ]),
    "Hisyam": ("Impor Neo4j", [
        "Impor idempoten (MERGE berdasarkan identitas lalu SET agregat). Impor kedua dengan data sama menghapus "
        "0 relasi basi dan menghasilkan versi sama.",
        "Isi graf: {nodes}. Relasi: {edges}.",
        "Pemeriksaan keutuhan: 0 node ganda, 0 label atau relasi di luar skema, 0 siklus ISA, 0 self-loop "
        "CO_OCCURS_WITH, dan 0 node terisolasi.",
        "`rsbp infer`: 113/113 kueri uji lolos di Neo4j, 0 beda dengan cermin Python.",
    ]),
    "Maulana": ("Analisis jaringan", [
        "Graf Skill/Technology tidak berarah, gabungan: {g_nodes} simpul, {g_edges} relasi, densitas {g_density}, "
        "{g_com} komunitas Louvain (seed 42), modularity {g_mod}. Stabilitas antar-seed 0–9: rata-rata kesepakatan "
        "pasangan {seed_mean} (minimum {seed_min}).",
        "Primer saja: {p_nodes} simpul, {p_edges} relasi, {p_com} komunitas, modularity {p_mod}; {p_iso} simpul "
        "terisolasi. Irisan 10 teratas dengan gabungan: degree {ov_deg}, PageRank {ov_pr}, betweenness {ov_bt}.",
        "PageRank tertinggi (gabungan): {top_pr}. Betweenness tertinggi: {top_bt}.",
    ]),
}


def main() -> None:
    kerja = Kerja()
    k = load_knowledge()
    tests = {t["test_id"]: t for t in load_tests()}
    result = evaluate_tests(kerja.g.run, kerja.g, list(tests.values()))
    passed = {r["test_id"]: r["passed"] for r in result["results"]}
    net = json.loads(Path("reports/network/summary.json").read_text(encoding="utf-8"))
    summary = json.loads(Path("reports/extraction/summary.json").read_text(encoding="utf-8"))
    with open("data/processed/entries.csv", encoding="utf-8-sig", newline="") as stream:
        corpus = {r["entry_id"]: r["corpus"] for r in csv.DictReader(stream) if r["in_scope"] == "1"}
    unk = [e for e, r in kerja.x.predictions.items() if r["role"] == "Unknown"]
    prim = summary["coverage_by_source"]["mendeley"]
    labels = Counter(l for (l, _) in kerja.g.nodes)
    edges = Counter(e["type"] for e in kerja.g.edges)
    g, p = net["gabungan"], net["primer"]
    fill = {
        "domains": len(k.domains), "tech": len(k.technologies), "skill": len(k.skills), "roles": len(k.roles),
        "aliases": ribu(sum(len(t.aliases) for t in list(k.technologies.values()) + list(k.skills.values()))),
        "isa": edges["ISA"],
        "cov_all": num(summary["entries_without_entity_pct"], 2), "cov_prim": num(prim["without_entity_pct"], 2),
        "unk": ribu(len(unk)), "unk_prim": sum(1 for e in unk if corpus.get(e) == "primer"),
        "nodes": ", ".join(f"{n} {labels[n]}" for n in ("Domain", "JobRole", "Skill", "Technology")),
        "edges": ", ".join(f"{t} {ribu(edges[t])}" for t in sorted(edges)),
        "g_nodes": g["nodes"], "g_edges": ribu(g["edges"]), "g_density": num(g["density"], 4), "g_com": g["communities"],
        "g_mod": num(g["modularity"], 3), "seed_mean": num(net["seed_stability_gabungan"]["mean_pair_agreement"], 3),
        "seed_min": num(net["seed_stability_gabungan"]["min_pair_agreement"], 3),
        "p_nodes": p["nodes"], "p_edges": p["edges"], "p_com": p["communities"], "p_mod": num(p["modularity"], 3),
        "p_iso": p["isolates"], "ov_deg": net["top10_overlap_vs_gabungan"]["primer"]["degree"],
        "ov_pr": net["top10_overlap_vs_gabungan"]["primer"]["pagerank"],
        "ov_bt": net["top10_overlap_vs_gabungan"]["primer"]["betweenness"],
        "top_pr": daftar(g["top10"]["pagerank"][:5]), "top_bt": daftar(g["top10"]["betweenness"][:5]),
    }
    for number, (who, name, roles, domains, rule) in enumerate(IRISAN, 1):
        L = []; add = L.append
        add(f"# Draf subbab irisan {name} ({who})")
        add("")
        add("> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis")
        add("> pengetahuan; rincian per peran dan penjelasan lengkap ada di "
            f"[irisan/{number}-{who.lower()}.md](irisan/{number}-{who.lower()}.md).")
        add("")
        add(f"## Profil kebutuhan peran irisan {name}")
        add("")
        for role in roles:
            f = kerja.facts(role)
            node = kerja.g.nodes[("JobRole", role)]
            m = {x: kerja.methods[(role, x)] for x in ("title", "text_explicit", "dominant_domain")}
            doms = sorted(e[1] for e, _ in kerja.g._role_edges(role, "REQUIRES_DOMAIN"))
            text = (f"**{role}** ditetapkan pada {ribu(f['entri'])} entri ({node['frequency_primary']} di korpus primer): "
                    f"{ribu(m['title'])} dari judul, {m['text_explicit']} dari sebutan di kalimat, dan "
                    f"{m['dominant_domain']} dari domain dominan. Peran ini membutuhkan domain {daftar(doms)}. ")
            if f["core"]:
                text += (f"Skill intinya (frekuensi ≥ {f['p']['min_frequency']} dan proporsi ≥ 5%) adalah "
                         + daftar([f"{s['skill']} ({s['frekuensi']})" for s in f["core"]]) + ". ")
            if f["eks"]:
                text += ("Teknologi yang paling sering disebut bersama peran ini: "
                         + daftar([f"{t['teknologi']} ({t['bukti_eksplisit']})" for t in f["eks"][:5]])
                         + f"; total {len(f['eks'])} teknologi eksplisit dan {len(f['kan'])} kandidat dari taksonomi. ")
            else:
                text += f"Tidak ada teknologi eksplisit; {len(f['kan'])} teknologi hanya kandidat dari taksonomi. "
            if f["comp"]:
                text += "Pelengkap teratas (jumlah NPMI): " + daftar([c["rekomendasi"] for c in f["comp"][:3]]) + "."
            add(text)
            add("")
            if f["entri"] < 60:
                add(f"*Catatan: peran ini hanya {f['entri']} entri, sehingga skill inti dan pelengkapnya mudah berubah oleh "
                    "beberapa lowongan. Laporkan sebagai indikasi.*")
                add("")
        info = RULE_TEXT[rule]
        add(f"## Aturan {info['judul']}")
        add("")
        add("**Representasi.** " + info["representasi"])
        add("")
        add("**Alasan desain.** " + info["alasan"])
        add("")
        if rule == "R5":
            total = sum(kerja.methods.values())
            add("**Validasi.** Sebaran metode penetapan untuk " + ribu(total) + " entri dalam cakupan:")
            add("")
            add("| Metode | Entri | Persen |")
            add("|---|---:|---:|")
            for key, label in (("title", "Judul lowongan"), ("text_explicit", "Sebutan di kalimat"),
                               ("dominant_domain", "Domain dominan"), ("unknown", "Unknown")):
                n = sum(v for (r, m), v in kerja.methods.items() if m == key)
                add(f"| {label} | {ribu(n)} | {num(100 * n / total)}% |")
            add("")
            add("Tes unit `tests/test_extract.py` memeriksa urutan prioritas, pola baru, dan kasus negatif "
                "(`test_review_v2_title_patterns`, `test_non_role_titles_give_no_role`). Perubahan v2 menurunkan Unknown "
                "dari 980 menjadi 914 tanpa mengubah peran entri split test mana pun.")
        else:
            ids = info["uji"]
            ok = sum(passed[i] for i in ids)
            add(f"**Validasi.** {len(ids)} kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini "
                f"(termasuk kasus negatif); {ok} dari {len(ids)} lolos, baik di cermin Python maupun di Neo4j.")
            neg = [i for i in ids if tests[i]["expect"] in ("not_contains", "empty", "kandidat")]
            add(f"Kasus negatif: {', '.join(neg)}.")
            if rule == "R4":
                add("Pada aturan lama (bobot mentah) T111 dan T112 gagal: Analisis Data dan Pengembangan Perangkat Lunak "
                    "menjadi pelengkap Backend Developer dan Data Analyst.")
        add("")
        role_a, ent_a, role_b, ent_b = info["contoh"]
        add("**Contoh penjelasan.**")
        add("")
        for role, entity in ((role_a, ent_a), (role_b, ent_b)):
            res = kerja.x.explain(role, entity, max_evidence=1) if entity else kerja.x.explain(role)
            target = next((c for c in res["kesimpulan"] if c["aturan"].startswith(rule)),
                          next(c for c in res["kesimpulan"] if not c["aturan"].startswith("R5")))
            mark = "✓" if target["hasil"] else "✗"
            add(f"- *{res['pertanyaan']}* {target['aturan']} {mark}: {target['alasan']}")
            if res["bukti"] and target["hasil"]:   # kalimat hanya mendukung kesimpulan positif
                b = res["bukti"][0]
                add(f"  Kalimat bukti (`{b['entry_id']}`, {b['korpus']}): “{b['kalimat'].replace('[[', '**').replace(']]', '**')}”")
        add("")
        title, items = LINTAS[who]
        add(f"## Tanggung jawab lintas: {title}")
        add("")
        for item in items:
            add("- " + item.format(**fill))
        add("")
        out = Path(f"docs/laporan/bab-irisan-{who.lower()}.md")
        out.write_text("\n".join(L) + "\n", encoding="utf-8")
        print("ditulis", out, len(L), "baris")


if __name__ == "__main__":
    main()

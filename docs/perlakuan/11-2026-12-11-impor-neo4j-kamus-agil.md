# 11 — Impor graf kamus Agil ke Neo4j (11 Des 2026)

**Tujuan.** Atas permintaan Agil, graf hasil kamus Technology yang sudah diperluas
(perlakuan 01 dan 02) dimasukkan ke Neo4j lokal.

**Cara.** Kode Neo4j milik Hisyam (`graphdb.py`, `inference.py`, `network.py`) hanya ada di repo
`..\FP-RSBP`. Supaya laporan di repo itu tidak tertimpa, perintah dijalankan dari folder kerja
sementara berisi `cypher/` dan `kueri_uji_inferensi.csv` dari `FP-RSBP`, serta
`nodes.csv`, `edges.csv`, `evidence.csv`, dan kamus dari `FP`. Password dibaca dari
`FP-RSBP\.env` ke environment tanpa dicetak.

```powershell
# Docker Desktop dinyalakan, lalu di FP-RSBP:  docker compose up -d
python -m rsbp import --twice
python -m rsbp integrity
python -m rsbp infer
python -m rsbp network --write-neo4j
```

**Hasil.**

| Ukuran | Sebelum (kamus-v1) | Sesudah (kamus Agil) |
| --- | ---: | ---: |
| `import_version` | `1d04de737797acfc` | `e53a2a134b5db17d` |
| Technology | 235 | 287 |
| Domain / JobRole / Skill | 55 / 23 / 80 | 55 / 23 / 80 |
| `CO_OCCURS_WITH` | 8.481 | 9.228 |
| `ISA` | 292 | 344 |
| `REQUIRES_SKILL` | 901 | 898 |
| `USES_TECH` | 1.275 | 1.371 |

- Impor dua kali menghasilkan angka identik (**idempoten**). Impor pertama membersihkan 36 relasi
  versi lama.
- Keutuhan: 0 anomali dari 9 cek Neo4j dan 4 cek CSV, tanpa node terisolasi di graf.
- Inferensi: kueri uji **32/32**, 0 perbedaan dengan cermin Python.
- Centrality ditulis ulang: 337 node jaringan punya skor, tidak ada skor basi dari kamus-v1, dan
  30 teknologi yang tidak muncul di korpus memang tanpa skor. Jaringan gabungan: 337 node,
  9.228 sisi, 6 komunitas, modularity 0,249. Jaringan primer: 133 node, modularity 0,529.

**Berkas.** `reports/neo4j-kamus-agil/` berisi `neo4j/`, `inference/`, `network/`, `figures/`,
serta `neo4j_sebelum.json` dan `neo4j_sesudah.json`.

**Perlu diketahui.**
- Database Neo4j lokal sekarang berisi graf kamus Agil, belum kamus beku tim. Setelah Pradipta
  membekukan `kamus-v2-final`, Hisyam tetap melakukan impor final (Sab 12 Des 20.00) dan Maulana
  menjalankan `network --write-neo4j` final.
- Kontainer lain milik Docker (`lksaas-dev-*`) ikut menyala otomatis saat Docker Desktop
  dinyalakan. Kontainer itu tidak disentuh.

**Mengembalikan ke kamus-v1.** Dari folder `FP-RSBP`, isi `NEO4J_PASSWORD` dari `.env`, lalu
jalankan `rsbp import --twice` dan `rsbp network --write-neo4j`. Relasi dan node versi lain
dibersihkan otomatis lewat `import_version`.

# 15 — Graf integrasi Agil + Andie dan impor ke Neo4j (11 Des 2026)

**Tujuan.** Analisis jaringan dan Neo4j memakai kamus terbaru dari kedua anggota, sebagai calon yang
akan dibekukan Pradipta.

**Yang dilakukan.**
1. Folder integrasi sementara = salinan `FP` (data, kamus, kode) + `skill.csv`/`domain.csv` Andie,
   lalu dijalankan `rsbp check-taxonomy` dan `rsbp extract`.
2. `nodes.csv`, `edges.csv`, `evidence.csv`, dan keempat kamus hasil integrasi disalin ke
   `..\FP-Maulana\data\processed\` dan `resource\dictionaries\` sebagai masukan Maulana.
   Ringkasan ekstraksi disimpan di `FP-Maulana\data\processed\integrasi\extraction_summary.json`.
3. Docker Desktop ternyata tertutup, jadi dinyalakan ulang, lalu `docker compose up -d` dijalankan
   dari `FP-RSBP`.
4. Dari folder kerja sementara (memakai `cypher/` FP-RSBP): `rsbp import --twice`, `integrity`, `infer`.

**Hasil ekstraksi (9.710 entri).** Penyebutan Skill 12.453 → 13.391; entri tanpa entitas
32,43% → 31,47% (primer 30,41% → 29,25%); 89 dari 89 skill muncul.

**Hasil Neo4j.**

| Ukuran | Nilai |
| --- | --- |
| `import_version` | `3d535a55a29c4bad` (menggantikan `e53a2a134b5db17d` dari perlakuan 11) |
| Node | Domain 55, JobRole 23, Skill 89, Technology 287 |
| Relasi | ISA 344, PART_OF 89, REQUIRES_DOMAIN 46, REQUIRES_SKILL 975, USES_TECH 1.380, CO_OCCURS_WITH 10.044 |
| Idempoten | Ya; 15 relasi versi sebelumnya dibersihkan |
| Keutuhan | 0 anomali (CSV dan Neo4j), 0 isolat |
| Kueri uji inferensi | **32/32**, 0 perbedaan dengan cermin Python |

Laporan disalin ke `FP\reports\neo4j-integrasi\`.

**Mengembalikan.** Lihat perlakuan 11. Impor ulang dari folder lain mengganti graf ini, dan
relasi versi lain dibersihkan lewat `import_version`.

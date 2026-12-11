# Tugas 5 — Maulana: Analisis Jaringan

## ✅ Fokus MINGGU INI (Sen 7 – Min 13 Des 2026) — wajib selesai

- [ ] Jalankan `rsbp network` dan `python -m unittest tests.test_network -v`; buka gambar di
      `reports/figures/` dan tabel di `reports/network/`.
- [ ] Jadi **anotator B**: isi `data/annotation/anotasi_B.csv` (100 entri) sampai **Min 13 Des**,
      mengikuti `docs/evaluasi/pedoman-anotasi.md` (jangan melihat anotasi A).
- [ ] Siapkan daftar pertanyaan kewajaran komunitas untuk "pihak berlatar belakang TI"
      (proposal 3.8), mis. dosen/asisten/teman praktisi.

## 📅 Minggu 2 (14 – 20 Des)

- [ ] Sesudah kamus final: `rsbp network --write-neo4j` (butuh Neo4j dari Hisyam).
- [ ] Telaah kewajaran 10 entitas teratas & komposisi komunitas bersama pihak berlatar TI; catat
      tingkat kesesuaian (mis. berapa dari 10 entitas/komunitas yang dinilai wajar).
- [ ] Screenshot Neo4j Browser/Bloom memakai `cypher/40-visualisasi.cypher`.
- [ ] Tulis bab hasil (draf di bawah).

## Tanggung jawab

| Bagian | Keluaran |
| --- | --- |
| Proyeksi | Graf tak berarah Skill/Technology dengan `CO_OCCURS_WITH` (tanpa Domain/JobRole) |
| Centrality | Degree, closeness, betweenness (tak berbobot), PageRank (berbobot) |
| Komunitas | Louvain berbobot, `seed=42`, modularity, uji stabilitas seed |
| Hasil | Tabel top-10, tabel komunitas, visualisasi, perbandingan korpus |
| Tambahan | Kewajaran komunitas, screenshot Neo4j, bab hasil |

## Berkas milik

- `src/rsbp/network.py`
- `cypher/40-visualisasi.cypher` (kueri screenshot Browser/Bloom)
- `tests/test_network.py`
- Keluaran: `reports/network/` (metrics_*, top10_*, communities_*, summary.json),
  `reports/figures/` (top10_*.png, jaringan_*.png), `data/processed/network_metrics.csv`

## Menjalankan

```powershell
.\.venv\Scripts\python.exe -m rsbp network
.\.venv\Scripts\python.exe -m rsbp network --write-neo4j   # simpan skor ke node Neo4j untuk Bloom
.\.venv\Scripts\python.exe -m unittest tests.test_network -v
```

## Hasil saat ini (kamus-v1, terukur)

| Korpus | Node | Edge | Densitas | Komponen | Isolat | Komunitas | Modularity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gabungan | 285 | 8.481 | 0,21 | 3 | 2 | 6 | 0,251 |
| Primer (Mendeley) | 131 | 323 | 0,04 | 20 | 17 | 26 | 0,537 |
| Gabungan tanpa baris berflag | 285 | 8.481 | 0,21 | 3 | 2 | 6 | 0,251 |

Sepuluh teratas (gabungan):

| # | Degree | Betweenness | PageRank |
| ---: | --- | --- | --- |
| 1 | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak |
| 2 | Komunikasi | SQL | JavaScript |
| 3 | SQL | Komunikasi | SQL |
| 4 | Python | Pengujian Perangkat Lunak | Komunikasi |
| 5 | Java | Python | Python |
| 6 | Kerja Sama Tim | JavaScript | CSS |
| 7 | JavaScript | Git | HTML |
| 8 | MySQL | Pemecahan Masalah | Analisis Data |
| 9 | Pemecahan Masalah | Keamanan Informasi | Java |
| 10 | Berpikir Analitis | Java | PHP |

Komunitas Louvain (gabungan): 0 Data & AI (101 node: SQL, Python, Analisis Data, AWS, Power BI),
1 Web (70: JavaScript, CSS, HTML, PHP, MySQL, React, Laravel), 2 Rekayasa perangkat lunak
Java/enterprise + QA (61: Java, Spring Boot, OOP, Pengujian, Agile), 3 Kompetensi umum +
infrastruktur (51: Komunikasi, Kerja Sama Tim, Linux, Troubleshooting), dan 2 isolat.

Stabilitas: seed 0–9 menghasilkan 5–6 komunitas; kesesuaian keanggotaan berpasangan rata-rata
0,83 (minimum 0,72) terhadap seed 42. Top-10 korpus primer hanya beririsan 3–4 entitas dengan
gabungan — hasil sangat dipengaruhi komposisi korpus; laporkan keduanya.

## Draf bab laporan: Hasil Analisis Jaringan

Proyeksi berisi Skill dan Technology saja; bobot sisi adalah jumlah entri yang memuat pasangan
tersebut. Degree adalah jumlah tetangga (bukan jumlah bobot; strength dilaporkan terpisah).
Closeness dan betweenness dihitung tak berbobot; varian berbobot dengan jarak `1/weight` tersedia
di `metrics_*.csv` sebagai pembanding. PageRank dan Louvain memakai bobot sebagai kekuatan.

Pada korpus gabungan, skill generik (Pengembangan Perangkat Lunak, Komunikasi) dan teknologi
dasar lintas peran (SQL, Python, JavaScript, Java) menempati posisi sentral di keempat metrik.
SQL dan Pengujian Perangkat Lunak menonjol pada betweenness, konsisten dengan perannya sebagai
penghubung antara klaster data, web, dan rekayasa perangkat lunak. Komunitas memisahkan ekosistem
Data & AI, Web (PHP/JavaScript), dan Java/enterprise, sementara kompetensi umum membentuk klaster
sendiri karena muncul bersama di hampir semua jenis lowongan.

Batas interpretasi: frekuensi adalah jumlah entri (kalimat/daftar tag), bukan jumlah lowongan;
korpus portal tidak dirancang mewakili Indonesia; tidak ada dasar untuk klaim tren waktu.
Daftar tag (LinkedIn/Glints) menghasilkan banyak pasangan per entri sehingga menaikkan densitas.

# 18 — Visualisasi kueri S1–S6 dari Neo4j (11 Des 2026)

`FP-Maulana\scripts\visualisasi_neo4j.py` menjalankan kueri dari `cypher/40-visualisasi.cypher`
**apa adanya**, lalu menggambar hasilnya ke `reports/figures/neo4j_S1..S5.png`. Setiap gambar punya
tabel pendamping `.csv`, dan tabel S6 disimpan di `reports/network/neo4j_S6_top10.csv`.

| Kueri | Isi | Simpul / relasi |
| --- | --- | --- |
| S1 | Rantai Laravel → Backend Framework → Backend → Software Development | 4 / 3 |
| S2 | Backend Developer: domain, skill, dan teknologi dengan frekuensi ≥ 26 | 42 / 41 |
| S3 | Teknologi implisit Data Analyst lewat `ISA*` (25 jalur) | 31 / 30 |
| S4 | Komunitas 0, bobot ≥ 20 | 26 / 36 |
| S5 | Jembatan: 5 node betweenness tertinggi | 35 / 68 |
| S6 | Top-10 PageRank | Pengembangan Perangkat Lunak, JavaScript, SQL, … |

**Perbaikan selama pengerjaan (semua dicek dengan melihat gambarnya).**
1. Relasi terhitung ganda (S1 sempat 6 relasi untuk 3 langkah), karena jalur `ISA*` membawa ulang
   relasi sebelumnya. Diperbaiki dengan memakai id relasi sebagai kunci.
2. Tata letak pegas membuat label S2 bertumpuk dan S4 mampat. Diganti dengan tata letak sesuai
   bentuk: kolom per tingkat (S1, S3), cincin (S2), dan pegas per komponen (S4, S5).
3. S3 mengembalikan `r` dan `d` tanpa relasi `REQUIRES_DOMAIN`, sehingga peran tampak terputus.
   Relasi yang dipakai MATCH pertama diambil terpisah lalu digabungkan.

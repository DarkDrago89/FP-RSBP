# 17 — Analisis jaringan Maulana pada graf integrasi (11 Des 2026)

**Perintah** (di `FP-Maulana`): `rsbp network --write-neo4j`, lalu tes.

| Korpus | Simpul | Sisi | Densitas | Komunitas | Modularity |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gabungan | 346 | 10.044 | 0,168 | 6 (4 utama + 2 isolat) | 0,242 |
| Primer | 139 | 349 | 0,036 | 26 | 0,546 |
| Gabungan tanpa flag | 346 | 10.044 | 0,168 | 6 | 0,242 |

- Stabilitas seed 0–9: 5–7 komunitas, kesesuaian berpasangan rata-rata 0,845 (min 0,738).
- Irisan top-10 primer dengan gabungan: degree 5, closeness 4, betweenness 2, PageRank 3.
- Skor ditulis ke 346 node Neo4j. Cek silang: tidak ada skor basi, dan tidak ada node jaringan tanpa skor.
- `reports/network/` dan `reports/figures/` di FP-Maulana dibuat ulang (versi zip berbasis kamus-v1).

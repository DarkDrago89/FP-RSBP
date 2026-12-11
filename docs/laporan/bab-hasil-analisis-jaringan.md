# Draf Bab — Hasil Analisis Jaringan

Penulis bagian: Maulana. Angka berasal dari `reports/network/summary.json` pada graf integrasi
pra-beku (kamus Technology Agil + kamus Skill Andie, 11 Desember 2026), `seed=42`, NetworkX 3.4.2.
Sesudah kamus dibekukan, jalankan ulang `rsbp network --write-neo4j` dan
`scripts/visualisasi_neo4j.py`, lalu perbarui angka di bab ini.

## 4.x Hasil Analisis Jaringan

**Proyeksi.** Jaringan berisi simpul Skill dan Technology yang dihubungkan `CO_OCCURS_WITH`, tanpa
Domain dan JobRole. Bobot sisi adalah jumlah entri yang memuat pasangan tersebut. Degree adalah
jumlah tetangga (bukan jumlah bobot). Closeness dan betweenness dihitung tak berbobot, sedangkan
PageRank dan Louvain memakai bobot sebagai kekuatan hubungan.

| Korpus | Simpul | Sisi | Densitas | Komponen | Isolat | Komunitas | Modularity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gabungan | 346 | 10.044 | 0,168 | 3 | 2 | 6 | 0,242 |
| Primer (Mendeley) | 139 | 349 | 0,036 | 20 | 17 | 26 | 0,546 |
| Gabungan tanpa baris berflag | 346 | 10.044 | 0,168 | 3 | 2 | 6 | 0,242 |

Membuang 66 baris berflag dari penerbit tidak mengubah struktur: sepuluh teratas di keempat metrik
identik (10/10). Korpus primer jauh lebih jarang dan terpecah, sehingga modularity-nya lebih tinggi.

**Sepuluh entitas teratas.**

*Korpus gabungan*

| # | Degree | Closeness | Betweenness | PageRank |
| ---: | --- | --- | --- | --- |
| 1 | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak |
| 2 | Komunikasi | Komunikasi | Komunikasi | JavaScript |
| 3 | SQL | SQL | SQL | SQL |
| 4 | Java | Python | Python | Komunikasi |
| 5 | Python | Java | Java | Python |
| 6 | JavaScript | Kerja Sama Tim | Pengujian Perangkat Lunak | CSS |
| 7 | Kerja Sama Tim | JavaScript | JavaScript | HTML |
| 8 | MySQL | Pemecahan Masalah | Git | Java |
| 9 | Manajemen Basis Data | Manajemen Basis Data | Manajemen Basis Data | Analisis Data |
| 10 | Pemecahan Masalah | MySQL | Pemecahan Masalah | PHP |

*Korpus primer (Mendeley saja)*

| # | Degree | Closeness | Betweenness | PageRank |
| ---: | --- | --- | --- | --- |
| 1 | MySQL | Pemeliharaan Aplikasi | Pemeliharaan Aplikasi | Pengembangan Backend |
| 2 | PHP | Pengembangan Backend | MySQL | Pemeliharaan Aplikasi |
| 3 | Pemeliharaan Aplikasi | Integrasi Sistem | Pengembangan Backend | Kerja Sama Tim |
| 4 | Pengembangan Backend | PHP | Kerja Sama Tim | Instalasi Perangkat |
| 5 | Java | Kerja Sama Tim | Pengembangan Perangkat Lunak | MySQL |
| 6 | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak | Keamanan Informasi | Pengembangan Perangkat Lunak |
| 7 | Laravel | Java | Java | PHP |
| 8 | Python | MySQL | Deployment Aplikasi | Pengembangan Frontend |
| 9 | Integrasi Sistem | Laravel | PHP | Java |
| 10 | Kerja Sama Tim | Pengembangan Frontend | Analisis Kebutuhan | Troubleshooting |

![Sepuluh teratas korpus gabungan](../../reports/figures/top10_gabungan.png)

Pada korpus gabungan, skill generik (Pengembangan Perangkat Lunak, Komunikasi) dan teknologi dasar
lintas peran (SQL, Python, Java, JavaScript) menempati posisi sentral di keempat metrik. SQL berada
di tiga besar setiap metrik, sesuai perannya sebagai penghubung klaster data, web, dan rekayasa
perangkat lunak. Pengujian Perangkat Lunak dan Git hanya menonjol pada betweenness: keduanya
menjadi jembatan antarkelompok walaupun tidak termasuk yang paling sering muncul.

Pada korpus primer, posisi sentral didominasi tumpukan web PHP/MySQL/Laravel dan pemeliharaan
aplikasi. Irisan sepuluh teratas primer dengan gabungan hanya 5 (degree), 4 (closeness),
2 (betweenness), dan 3 (PageRank). Artinya hasil **sangat bergantung pada komposisi korpus**, dan
keduanya harus dilaporkan berdampingan.

**Komunitas Louvain (gabungan).**

| Komunitas | Simpul (Tech/Skill) | Domain dominan | Anggota teratas | Tafsiran |
| ---: | --- | --- | --- | --- |
| 0 | 106 (78/28) | Quality Assurance, Networking & SysAdmin, Backend | Pengembangan Perangkat Lunak, Java, Pengujian Perangkat Lunak, Metodologi Agile, Microsoft SQL Server, .NET, Spring Boot, C# | Rekayasa perangkat lunak enterprise (Java/.NET), QA, dan infrastruktur |
| 1 | 92 (58/34) | Machine Learning & AI, Data Analytics, Enterprise Systems | SQL, Komunikasi, Python, Analisis Data, Kerja Sama Tim, Pemecahan Masalah, Statistika, Power BI | Data & AI beserta kompetensi umum |
| 2 | 88 (76/12) | Backend, Frontend, UI/UX Design | JavaScript, CSS, HTML, PHP, MySQL, Pengembangan Backend, React, Git | Pengembangan web |
| 3 | 58 (43/15) | Data Engineering, DevOps, Cloud Computing | Manajemen Basis Data, AWS, ETL & Pipeline Data, Rekayasa Data, Google Cloud Platform, Azure, Apache Spark, Kubernetes | Rekayasa data dan cloud |
| 4, 5 | 1 + 1 | — | ArcGIS, JWT | Isolat (tidak punya pasangan co-occurrence) |

![Komunitas 0 dari Neo4j](../../reports/figures/neo4j_S4.png)

![Jembatan antarkomunitas dari Neo4j](../../reports/figures/neo4j_S5.png)

**Stabilitas.** Louvain dijalankan dengan seed 0–9. Hasilnya 5–7 komunitas, dengan kesesuaian
keanggotaan berpasangan rata-rata 0,845 (minimum 0,738) terhadap seed 42. Sebagian besar pasangan
simpul tetap berada di komunitas yang sama, tetapi jumlah komunitas dan sebagian keanggotaan
berubah antar-seed. Karena itu tafsiran komunitas dibaca sebagai pola kasar, bukan batas yang tegas.

**Pengaruh kamus.** Struktur komunitas ikut berubah ketika kamus diperluas:

| Versi kamus | Simpul | Sisi | Modularity | Simpul primer | Modularity primer |
| --- | ---: | ---: | ---: | ---: | ---: |
| kamus-v1 (7 Des) | 285 | 8.481 | 0,251 | 131 | 0,537 |
| + Technology Agil | 337 | 9.228 | 0,249 | 133 | 0,529 |
| + Skill Andie (integrasi) | 346 | 10.044 | 0,242 | 139 | 0,546 |

Pada kamus-v1, kompetensi umum dan infrastruktur membentuk klaster sendiri. Setelah skill basis
data dan rekayasa data ditambahkan, muncul klaster Rekayasa data dan cloud (komunitas 3), dan
kompetensi umum bergabung ke klaster Data & AI. Komunitas adalah hasil kamus dan korpus, bukan
kategori yang pasti ada di pasar kerja.

**Telaah kewajaran.** [ISI SETELAH PENILAIAN] Butir dan instrumennya ada di
`docs/evaluasi/kuesioner-kewajaran.md` dan `data/annotation/kewajaran_isian.csv`. Rekapnya dihitung
dengan `scripts/rekap_kewajaran.py`.

**Batas interpretasi.**
- Frekuensi adalah jumlah entri (kalimat atau daftar tag), bukan jumlah lowongan.
- Korpus portal tidak dirancang mewakili seluruh Indonesia, dan tidak ada dasar untuk klaim tren waktu.
- Daftar tag (LinkedIn/Glints) menghasilkan banyak pasangan per entri sehingga menaikkan densitas.
- Sentralitas skill generik sebagian berasal dari kebiasaan penulisan iklan, bukan semata
  pentingnya skill tersebut.

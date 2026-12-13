# Draf Bab — Hasil Analisis Jaringan

Penulis bagian: Maulana. Angka berasal dari `reports/network/summary.json` pada graf kamus beku v2
(12 Desember 2026, impor Neo4j `75bd87253a232b1d`), `seed=42`, NetworkX 3.4.2, sesudah
`rsbp network --write-neo4j` dan `scripts/visualisasi_neo4j.py`.

## 4.x Hasil Analisis Jaringan

**Proyeksi.** Jaringan berisi simpul Skill dan Technology yang dihubungkan `CO_OCCURS_WITH`, tanpa
Domain dan JobRole. Bobot sisi adalah jumlah entri yang memuat pasangan tersebut. Degree adalah
jumlah tetangga (bukan jumlah bobot). Closeness dan betweenness dihitung tak berbobot, sedangkan
PageRank dan Louvain memakai bobot sebagai kekuatan hubungan.

| Korpus | Simpul | Sisi | Densitas | Komponen | Isolat | Komunitas | Modularity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gabungan | 354 | 10.087 | 0,161 | 3 | 2 | 6 | 0,249 |
| Primer (Mendeley) | 140 | 345 | 0,036 | 20 | 17 | 27 | 0,546 |
| Gabungan tanpa baris berflag | 354 | 10.087 | 0,161 | 3 | 2 | 6 | 0,249 |

Membuang 66 baris berflag dari penerbit tidak mengubah struktur: sepuluh teratas di keempat metrik
identik (10/10). Korpus primer jauh lebih jarang dan terpecah, sehingga modularity-nya lebih tinggi.

**Sepuluh entitas teratas.**

*Korpus gabungan*

| # | Degree | Closeness | Betweenness | PageRank |
| ---: | --- | --- | --- | --- |
| 1 | Komunikasi | Komunikasi | Komunikasi | JavaScript |
| 2 | SQL | SQL | SQL | Pengembangan Perangkat Lunak |
| 3 | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak | Python | SQL |
| 4 | Java | Python | Java | Komunikasi |
| 5 | Python | Java | Pengembangan Perangkat Lunak | Python |
| 6 | JavaScript | Kerja Sama Tim | Git | CSS |
| 7 | Kerja Sama Tim | JavaScript | JavaScript | HTML |
| 8 | MySQL | Pemecahan Masalah | Pengujian Perangkat Lunak | Java |
| 9 | Pemecahan Masalah | Manajemen Basis Data | AWS | Analisis Data |
| 10 | CSS | MySQL | Manajemen Basis Data | PHP |

*Korpus primer (Mendeley saja)*

| # | Degree | Closeness | Betweenness | PageRank |
| ---: | --- | --- | --- | --- |
| 1 | MySQL | Pemeliharaan Aplikasi | Pemeliharaan Aplikasi | Pengembangan Backend |
| 2 | PHP | Pengembangan Backend | Kerja Sama Tim | Pemeliharaan Aplikasi |
| 3 | Pemeliharaan Aplikasi | Integrasi Sistem | MySQL | Kerja Sama Tim |
| 4 | Java | Kerja Sama Tim | Pengembangan Backend | Instalasi Perangkat |
| 5 | Pengembangan Backend | PHP | Pengembangan Perangkat Lunak | MySQL |
| 6 | Pengembangan Perangkat Lunak | Pengembangan Perangkat Lunak | Keamanan Informasi | Pengembangan Perangkat Lunak |
| 7 | Laravel | Java | Java | PHP |
| 8 | Python | Laravel | Deployment Aplikasi | Pengembangan Frontend |
| 9 | Integrasi Sistem | Pengembangan Frontend | PHP | Java |
| 10 | Kerja Sama Tim | MySQL | Analisis Kebutuhan | Troubleshooting |

![Sepuluh teratas korpus gabungan](../../reports/figures/top10_gabungan.png)

Pada korpus gabungan, skill generik (Komunikasi, Pengembangan Perangkat Lunak) dan teknologi dasar
lintas peran (SQL, Python, Java, JavaScript) menempati posisi sentral di keempat metrik. Komunikasi
menjadi nomor satu pada degree, closeness, dan betweenness, dan SQL berada di tiga besar setiap
metrik, sesuai perannya sebagai penghubung klaster data, web, dan rekayasa perangkat lunak. Git,
Pengujian Perangkat Lunak, dan AWS hanya menonjol pada betweenness: ketiganya menjadi jembatan
antarkelompok walaupun tidak termasuk yang paling sering muncul. Dibanding graf pra-beku,
Pengembangan Perangkat Lunak turun dari peringkat pertama. Penyebab terbesarnya adalah alias
"programming" pada bentuk "X (Programming Language)" yang tidak lagi dihitung (evidence-nya turun
dari 587 menjadi 316).

Pada korpus primer, posisi sentral didominasi tumpukan web PHP/MySQL/Laravel dan pemeliharaan
aplikasi. Irisan sepuluh teratas primer dengan gabungan hanya 5 (degree), 4 (closeness),
2 (betweenness), dan 3 (PageRank). Artinya hasil **sangat bergantung pada komposisi korpus**, dan
keduanya harus dilaporkan berdampingan.

**Komunitas Louvain (gabungan).**

| Komunitas | Simpul (Tech/Skill) | Domain dominan | Anggota teratas (PageRank) | Tafsiran |
| ---: | --- | --- | --- | --- |
| 0 | 118 (88/30) | Networking & SysAdmin, Quality Assurance, Backend | Pengembangan Perangkat Lunak, Java, Pengujian Perangkat Lunak, Metodologi Agile, Microsoft SQL Server, .NET, Spring Boot, C# | Rekayasa perangkat lunak enterprise (Java/.NET), QA, dan infrastruktur |
| 1 | 115 (83/32) | Machine Learning & AI, Data Analytics, Data Engineering | SQL, Python, Analisis Data, Manajemen Basis Data, AWS, Statistika, ETL & Pipeline Data, Machine Learning | Data, AI, dan cloud data |
| 2 | 89 (78/11) | Backend, Frontend, UI/UX Design | JavaScript, CSS, HTML, PHP, MySQL, Pengembangan Backend, Git, React | Pengembangan web |
| 3 | 30 (13/17) | Enterprise Systems, Business Analysis, Backend | Komunikasi, Kerja Sama Tim, Pemecahan Masalah, Berpikir Analitis, Bahasa Inggris, Inisiatif dan Kemandirian, Kemauan Belajar, Kepemimpinan | Kompetensi umum (soft skill) bersama sistem enterprise dan analisis bisnis |
| 4, 5 | 1 + 1 | — | ArcGIS, JWT | Isolat (tidak punya pasangan co-occurrence) |

![Komunitas 0 dari Neo4j](../../reports/figures/neo4j_S4.png)

![Jembatan antarkomunitas dari Neo4j](../../reports/figures/neo4j_S5.png)

**Stabilitas.** Louvain dijalankan dengan seed 0–9. Hasilnya 5–6 komunitas (6 pada sembilan seed),
dengan kesesuaian keanggotaan berpasangan rata-rata 0,877 (minimum 0,775). Sebagian besar pasangan
simpul tetap berada di komunitas yang sama, tetapi jumlah komunitas dan sebagian keanggotaan
berubah antar-seed. Karena itu tafsiran komunitas dibaca sebagai pola kasar, bukan batas yang tegas.

**Pengaruh kamus.** Struktur komunitas ikut berubah ketika kamus diperluas:

| Versi kamus | Simpul | Sisi | Modularity | Simpul primer | Modularity primer |
| --- | ---: | ---: | ---: | ---: | ---: |
| kamus-v1 (7 Des) | 285 | 8.481 | 0,251 | 131 | 0,537 |
| + Technology Agil | 337 | 9.228 | 0,249 | 133 | 0,529 |
| + Skill Andie (integrasi, 11 Des) | 346 | 10.044 | 0,242 | 139 | 0,546 |
| Kamus beku v2 (12 Des) | 354 | 10.087 | 0,249 | 140 | 0,546 |

Pada kamus-v1, kompetensi umum dan infrastruktur membentuk klaster sendiri. Setelah skill basis
data dan rekayasa data ditambahkan, muncul klaster Rekayasa data dan cloud (komunitas 3), dan
kompetensi umum bergabung ke klaster Data & AI. Pada kamus beku v2, setelah alias generik
(`data-driven`, `scalable`, "programming" sebelum "language") dibuang dan CRM dipisah dari ERP,
kompetensi umum kembali membentuk klaster sendiri bersama sistem enterprise (komunitas 3), dan
rekayasa data serta cloud bergabung ke klaster Data & AI (komunitas 1). Komunitas adalah hasil
kamus dan korpus, bukan kategori yang pasti ada di pasar kerja.

**Telaah kewajaran.** Satu penilai berlatar TI dari luar tim menilai 14 butir: sepuluh entitas
PageRank teratas dan empat komunitas terbesar. Seluruh butir dinilai wajar, yaitu 10 dari 10 entitas
(skor rata-rata 4,30 dari 5) dan 4 dari 4 komunitas (rata-rata 4,50). Komentar penilai sejalan dengan
batas interpretasi di bawah: Pengembangan Perangkat Lunak dan Komunikasi dinilai wajar tetapi
sentral karena generik dan terhubung ke banyak simpul, bukan karena spesifik TI; Analisis Data
paling sering muncul (786 entri) tetapi berperingkat 9 karena PageRank mengukur keterhubungan,
bukan jumlah. Untuk komunitas, klaster web (JavaScript, HTML, CSS, PHP, React) dan klaster data/AI
dinilai sangat masuk akal (skor 5); komunitas 0 dinilai cukup koheren meski domain dominannya
campuran; dan label domain komunitas 3 ("Enterprise Systems") dinilai kurang mewakili karena
anggotanya soft skill yang tidak terikat domain. Karena penilainya satu orang, kesepakatan
antarpenilai tidak dapat dihitung. Butir dan instrumennya ada di `data/annotation/kewajaran_isian.csv`
dan isian penilai di `data/annotation/kewajaran_penilai1.csv`; rekapnya dihitung dengan
`scripts/rekap_kewajaran.py`.

**Batas interpretasi.**
- Frekuensi adalah jumlah entri (kalimat atau daftar tag), bukan jumlah lowongan.
- Korpus portal tidak dirancang mewakili seluruh Indonesia, dan tidak ada dasar untuk klaim tren waktu.
- Daftar tag (LinkedIn/Glints) menghasilkan banyak pasangan per entri sehingga menaikkan densitas.
- Sentralitas skill generik sebagian berasal dari kebiasaan penulisan iklan, bukan semata
  pentingnya skill tersebut.

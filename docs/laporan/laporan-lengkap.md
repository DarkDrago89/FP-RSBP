# Laporan FP-RSBP: Semantic Network Kebutuhan Skill Lowongan Kerja IT

Dirakit dari draf bab di `docs/laporan/` dengan `scripts/rakit_laporan.py`. Sunting draf babnya,
lalu rakit ulang; jangan menyunting berkas ini langsung.

## Daftar isi

1. Pengumpulan, pra-pemrosesan data, dan kamus
2. Skema semantic network
3. Rancangan dan hasil evaluasi ekstraksi
4. Hasil analisis jaringan
5. Irisan Agil
6. Irisan Andie
7. Irisan Pradipta
8. Irisan Hisyam
9. Irisan Maulana

## Pengumpulan, Pra-pemrosesan Data, dan Kamus

Penulis bagian: Agil Lukman Hakim Muchdi (5025241037). Angka diambil dari keluaran pipeline
7 Desember 2026 (`reports/preprocess/summary.json`, `reports/extraction/summary.json`).
Hasil evaluasi ekstraksi (3.8) diisi 13 Desember 2026 dari `reports/evaluation/`.

### 3.2 Pengumpulan Data

Sumber pengetahuan utama adalah dataset *Job Skill Requirements from IT Job Advertisements –
Indonesian IT Sector (2025)* versi 3 (Handayani, Mendeley Data, DOI 10.17632/zzy8v7ggkz.3,
CC BY 4.0). Berkas `job_sentences.csv` berisi 776 kalimat kebutuhan dan tanggung jawab dengan
259 kelompok posting hasil inferensi penerbit; 66 kalimat diberi flag kualitas oleh penerbit.
Codebook menyebut 777 kalimat, tetapi angka yang dilaporkan di sini adalah hasil pembacaan
aktual berkas versi 3.

Sebagai korpus tambahan, dipakai enam berkas hasil pengumpulan dari portal lowongan: tiga berkas
Glints (daftar tag skill per lowongan beserta judul), dua berkas Jobstreet (judul dan deskripsi
lengkap), dan satu workbook gabungan empat portal (Jobstreet, Glints, LinkedIn, Techinasia).
Penambahan ini mengubah batasan proposal 1.5.1. Oleh karena itu, setiap hasil utama juga
dilaporkan untuk korpus primer saja. Lisensi dan izin penggunaan data portal belum terverifikasi.

Semua berkas mentah disimpan tanpa diubah, dan SHA-256 setiap berkas dicatat setiap kali
pipeline dijalankan.

### 3.2.1 Pra-pemrosesan

Pra-pemrosesan dilakukan dengan Python (`rsbp preprocess`) dalam empat langkah.

**(1) Penyeragaman unit.** Unit analisis disebut *entri*. Untuk sumber berdeskripsi, satu entri
adalah satu kalimat. Untuk sumber yang hanya menyediakan tag (Glints, LinkedIn, Techinasia),
satu entri adalah satu daftar tag. Deskripsi Jobstreet dipecah menjadi kalimat pada tanda akhir
kalimat, titik koma, bullet, dan baris baru. Titik di dalam nama teknologi (Node.js, .NET) dan
singkatan (e.g., dll.) tidak dianggap akhir kalimat.

**(2) Deduplikasi bertingkat.**

| Sumber | Baris dibaca | Duplikat dibuang | Lowongan unik |
| --- | ---: | ---: | ---: |
| Mendeley v3 (primer) | 776 | 0 | 776 kalimat |
| Glints (3 berkas) | 419 | 104 (URL sama) | 315 |
| Jobstreet (2 berkas) | 433 | 69 (URL sama) + 35 (deskripsi identik) | 329 |
| Workbook Web Developer | 2.649 | 321 (baris identik) + 21 (deskripsi identik) | 2.307 |

URL dinormalisasi dengan membuang query dan fragment (parameter pelacakan berbeda untuk
lowongan yang sama). Deskripsi identik hanya dianggap duplikat jika panjangnya minimal
200 karakter, supaya daftar tag pendek yang kebetulan sama tidak terbuang. Kalimat identik di
dalam satu lowongan disimpan sekali.

**(3) Penyaringan cakupan IT.** Pencarian di portal ikut menjaring lowongan non-IT, sehingga
lowongan dikeluarkan berdasarkan aturan judul yang terdokumentasi. Judul yang memuat kata kunci
peran IT (analyst, developer, engineer, programmer, …) tetap dipertahankan walaupun memuat kata
pengecualian; contohnya "Sales Data Analyst" dan "Salesforce Developer". Pengecualian keras
(footwear, kurir, drafter, HSE, teknisi listrik) berlaku walaupun ada kata kunci IT.

| Kelompok yang dikeluarkan | Lowongan |
| --- | ---: |
| Desain grafis/kreatif | 224 |
| Pemasaran, penjualan, dan iklan | 176 |
| Fashion, interior, lighting, footwear | 57 |
| Administrasi, entri data, pengumpulan data | 52 |
| Lainnya (keuangan, gudang, kurir, HSE, teknisi, drafter, surveyor, riset politik) | 11 |
| **Total** | **520** |

**(4) Normalisasi teks untuk pencocokan.** Case folding, penghapusan entitas HTML (`&nbsp;`),
karakter zero-width, dan penyeragaman tanda kutip/strip dilakukan pada *representasi pencocokan*
yang panjangnya dibuat sama persis dengan teks asli. Dengan begitu, posisi hasil pencocokan dapat
dipetakan langsung ke posisi di teks mentah (`raw_start`/`raw_end`) dan evidence tetap dapat
ditelusuri. Untuk tampilan dan kunci duplikat dipakai teks bersih (spasi ganda dihapus). Tanda
baca yang merupakan bagian nama teknologi (C++, C#, .NET, Node.js) dipertahankan, dan teks
campuran Indonesia–Inggris diperlakukan apa adanya.

**Hasil.** Korpus akhir berisi **9.710 entri dalam cakupan**: 776 dari korpus primer dan 8.934
dari korpus tambahan. Rinciannya 8.360 kalimat dan 1.350 daftar tag.

| Sumber | Entri |
| --- | ---: |
| Mendeley (primer) | 776 |
| Jobstreet | 4.666 |
| Workbook – Jobstreet | 2.918 |
| Workbook – LinkedIn | 479 |
| Workbook – Glints | 396 |
| Glints | 254 |
| Workbook – Techinasia | 221 |

Data workbook mengandung artefak scraping berupa huruf terakhir token yang terpisah
(`PH P`, `CS S`, `React J S`, `JAV A`, `SOA P`). Artefak ini tidak dikoreksi di teks; artefak
yang ditemukan dipetakan sebagai alias eksplisit di kamus.

### 3.3 (bagian) Kamus Technology

Kamus Technology (`resource/dictionaries/technology.csv`) berisi **294 teknologi** (kamus beku v2, 12 Des 2026) dengan nama
baku, daftar alias, dan satu atau dua kategori induk (`ISA`) pada taksonomi domain. Contohnya,
`JS`, `Javascript`, dan `Java Script` dinormalisasi menjadi **JavaScript**, sedangkan `Lavarel`
menjadi **Laravel**. Alias pendek yang ambigu (Go, R, C) hanya diterima bila muncul sebagai item
daftar bahasa pemrograman.

Kamus disusun bertahap. Daftar awal berasal dari pengetahuan domain, lalu diperluas dengan
menelaah tag dan kata berfrekuensi tinggi yang belum terpetakan **hanya pada data di luar split
uji**. Perluasan ini menambah 52 teknologi dan menaikkan jumlah penyebutan Technology dari 9.148
menjadi 9.511. Alias generik yang tidak menyebut alat spesifik (mis. "spreadsheet") dihapus.

---

## Skema Semantic Network

Penulis bagian: Andie. Angka diambil dari Neo4j sesudah impor final kamus beku v2
(12 Desember 2026, `import_version 75bd87253a232b1d`) dan dicocokkan dengan keluaran
`scripts/gambar_skema.py` (`reports/skema_neo4j.md`).

### 3.4 Skema Semantic Network

**Label simpul.** Ada empat label sesuai proposal. Identitas setiap simpul adalah pasangan
`(label, name)` yang dijaga oleh constraint keunikan `name` per label.

| Label | Jumlah | Contoh |
| --- | ---: | --- |
| JobRole | 23 | Backend Developer, Data Analyst, QA Engineer |
| Domain | 55 | Backend, Data Analytics, Backend Framework |
| Skill | 90 | Perancangan API, Manajemen Basis Data, Rekayasa Data |
| Technology | 294 | Laravel, PostgreSQL, Docker, Python |

**Relasi.**

| Relasi | Asal → Tujuan | Jumlah | Asal data | Properti |
| --- | --- | ---: | --- | --- |
| `ISA` | Technology → Domain | 302 | Kurasi taksonomi | — |
| `ISA` | Domain → Domain | 49 | Kurasi taksonomi | — |
| `PART_OF` | Skill → Domain | 90 | Kurasi kamus skill | — |
| `REQUIRES_DOMAIN` | JobRole → Domain | 46 | Aturan peran (kurasi) | — |
| `REQUIRES_SKILL` | JobRole → Skill | 988 | Agregasi entri | `frequency`, `frequency_primary`, `explicit_frequency` |
| `USES_TECH` | JobRole → Technology | 1.059 | Agregasi entri | `frequency` |
| `USES_TECH` | Skill → Technology | 336 | Pola "skill + menggunakan + teknologi" | `frequency` |
| `CO_OCCURS_WITH` | Skill/Technology ↔ Skill/Technology | 10.087 | Satu pasangan unik per entri | `weight` |

![Skema semantic network di Neo4j](../../reports/figures/skema_neo4j.png)

*Gambar 3.x. Skema yang diambil dari Neo4j (`db.schema.visualization()` beserta jumlah relasi per
pasangan label). `CO_OCCURS_WITH` disimpan sekali per pasangan dengan urutan kanonis, sehingga
panahnya hanya menunjukkan arah penyimpanan. Secara makna relasi ini tak berarah. Rinciannya:
Skill–Skill 2.115, Skill–Technology 4.663, Technology–Technology 3.309.*

**Taksonomi tiga tingkat.**
- Level 1 terdiri atas 6 domain akar: Software Development, Data & AI, Infrastructure &
  Operations, Design, Business & Management, dan Professional Skills.
- Level 2 terdiri atas 19 bidang, misalnya Backend, Database, dan DevOps.
- Level 3 terdiri atas 30 kategori teknologi, misalnya Backend Framework dan Relational Database.

Sebanyak 248 teknologi mempunyai rantai `ISA` tiga langkah sampai ke domain akar, dan 39 teknologi
dua langkah. Contohnya Laravel → Backend Framework → Backend → Software Development.

Teknologi lintas bidang diberi lebih dari satu induk, misalnya Kotlin `ISA` Programming Language
dan Mobile Development. Karena itu taksonominya berupa *tangled hierarchy* yang tetap asiklik:
validator DFS tiga warna menemukan 0 siklus. `ISA` di sini adalah kategori praktis untuk pewarisan,
bukan subsumption OWL yang divalidasi secara formal.

**Kamus dwibahasa.** Setiap skill mempunyai alias Indonesia dan Inggris. Contohnya Basis Data
NoSQL dikenali dari "database non-relasional" dan "NoSQL databases", sedangkan Pengembangan
Perangkat Lunak dikenali dari "pengembangan sistem" dan "system development". Nama teknologi
tidak dijadikan Skill (Technology = alat/bahasa/framework, Skill = kemampuan). Validator menolak
nama yang sama di dua label dan alias yang menunjuk dua entitas. Kamus gabungan saat ini memuat
1.579 alias tanpa bentrok.

**Keputusan penempatan yang bisa diperdebatkan.** Database diletakkan di bawah Data & AI, CMS di
bawah Backend, dan Office Tool di bawah Professional Skills. Alasannya dicatat di
`docs/review/tinjauan-andie.md`. Intinya, peran yang membutuhkan basis data menunjuk domain
Database secara langsung, sehingga posisi induknya tidak mengubah hasil inferensi teknologi implisit.

---

## Rancangan dan hasil evaluasi ekstraksi

### 3.8 Rancangan dan Hasil Evaluasi Ekstraksi

**Sampel.** Seratus entri dipilih acak (`seed=42`), dengan **satu entri per kelompok lowongan**
supaya tidak ada kebocoran kelompok antar-split. Sampel terdiri atas 50 entri korpus primer dan
50 entri korpus tambahan. Sebanyak 60 entri dipakai sebagai split pengembangan (30 + 30) dan
40 entri sebagai **split uji tertahan** (20 + 20). Split ini dibuat dan dibekukan **sebelum**
kamus diperluas, dan selama perluasan kamus tidak ada entri split uji yang dilihat. Selain itu
disediakan 40 kasus sulit (alias pendek, tanda baca teknologi, baris berflag) yang dilaporkan
terpisah.

**Anotasi.** Tim melabeli ke-100 entri dengan frasa bebas (teknologi, skill, dan peran),
mengikuti pedoman tertulis: peran hanya jika tertulis eksplisit dan entitas di luar kamus dicatat
terpisah. Karena skor mencocokkan nama baku, setiap label unik (396 label) dipetakan ke nama baku
kamus. Label yang persis sama dengan nama atau alias kamus dipetakan langsung (115 label); 281
label sisanya diberi usulan otomatis yang lalu diverifikasi kelima anggota (54–57 baris per
orang). Anggota mengubah 18 usulan. Hasilnya, 15 entitas benar yang belum ada di kamus dicatat
sebagai entitas baru (celah kamus, bukan galat sistem), 49 label dibuang karena bukan kebutuhan
kerja TI, dan peran pada 50 entri tanpa judul ditetapkan Unknown sesuai pedoman. Kesepakatan
antar-anotator diukur dengan F1 berpasangan per jenis label pada 20 entri sampel (5 per split ×
korpus) yang dilabeli ulang oleh anotator kedua langsung dengan nama baku.

**Ukuran.** Precision, recall, dan F1 dihitung per jenis entitas (Technology, Skill) beserta
micro-average-nya, dengan pencocokan himpunan nama baku per entri. Entri tanpa positif dan tanpa
prediksi tidak menambah TP, FP, maupun FN. Kelengkapan kamus diukur sebagai persentase entri
tanpa entitas. Karena sampel uji kecil, ketidakpastian micro-F1 dilaporkan dengan interval
persentil 95% dari 1.000 ulangan bootstrap (`seed=42`). Unit resampling-nya adalah entri,
sama dengan unit sampling split. Skor juga dipecah per korpus sehingga hasil **korpus primer
saja** tersedia terpisah dari korpus tambahan.

Seluruh tabel di bawah dihasilkan oleh `rsbp eval-tables` (`reports/evaluation/tabel_bab.md`)
dan ditempel apa adanya, bukan diketik ulang.

| Ukuran (split uji, n = 40) | Precision | Recall | F1 |
| --- | ---: | ---: | ---: |
| Technology | 1,000 | 0,956 | 0,977 |
| Skill | 0,824 | 0,385 | 0,525 |
| Micro-average entitas | 0,904 | 0,552 | 0,685 |

Interval bootstrap 95% micro-F1: 0,573–0,757 (1000 ulangan, seed 42, unit entri).

| Korpus | Technology F1 | Skill F1 | Micro-F1 |
| --- | ---: | ---: | ---: |
| primer (n = 20) | 1,000 | 0,375 | 0,444 |
| tambahan (n = 20) | 0,976 | 0,589 | 0,753 |

| Kesepakatan anotator (F1 berpasangan) | Technology | Skill | Peran |
| --- | ---: | ---: | ---: |
| Anotasi tim vs anotator kedua (20 entri) | 0,936 | 0,641 | 0,824 |

**Pembacaan hasil.** Ekstraksi teknologi hampir sempurna (F1 0,977): teknologi disebut dengan nama
yang khas sehingga kamus dan alias menangkapnya. Skill jauh lebih sulit: precision tinggi (0,824)
tetapi recall rendah (0,385), artinya skill yang ditemukan sistem umumnya benar, tetapi banyak skill
yang ditulis anotator dengan frasa deskriptif (misalnya "Pelaporan pekerjaan" atau "Eskalasi penanganan insiden") tidak cocok dengan alias
kamus. Pola yang sama terlihat pada kesepakatan antar-anotator: dua manusia pun hanya sepakat 0,641
untuk skill, jauh di bawah teknologi (0,936), jadi batas atas yang realistis untuk skill memang
lebih rendah. Korpus primer (Mendeley, kalimat tunggal) memberi micro-F1 0,444, lebih rendah dari
korpus tambahan (0,753), karena kalimat tunggal jarang menyebut teknologi dan skill-nya lebih
deskriptif.

Penetapan peran dinilai terpisah: pada split uji F1 peran 0,682 (precision 0,556, recall 0,882).
Seluruh 8 positif palsu di korpus primer berasal dari entri tanpa judul yang gold-nya Unknown,
sementara sistem tetap menetapkan peran dari domain dominan. Di korpus tambahan (berjudul) F1
peran 0,833.

**Analisis galat.** Setiap galat (FN: gold menyebut, sistem tidak menemukan; FP: sistem menemukan,
gold tidak menyebut) diberi penyebab oleh pemilik domain entitasnya, sesuai pembagian tugas.
Seluruh 242 galat (92 di split uji, 150 di split pengembangan) sudah dianalisis
(`data/annotation/analisis_galat.csv`). Saat ditinjau ulang, 36 galat yang semula dicatat "alias
belum ada di kamus" ternyata menyebut teknologi (misalnya React.js untuk Pengembangan Frontend atau
REST API untuk Perancangan API), sehingga penyebabnya dikoreksi menjadi "tidak disebut eksplisit":
skill-nya disimpulkan anotator dari teknologi, sedangkan sistem tidak menyimpulkan skill dari
teknologi. Koreksi ini dicatat di kolom analisis tiap baris.

| Pemilik (domain) | Uji | Dev | Alias belum di kamus | Tidak disebut eksplisit | Peran ditebak dari domain | Salah cocok alias | Gold perlu dikoreksi | Lainnya |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Agil (Data Analytics, Business Analysis, Project Management, Professional Skills) | 24 | 36 | 13 | 29 | 4 | 10 | 2 | 2 |
| Andie (Backend, Frontend, UI/UX Design) | 13 | 30 | 5 | 28 | 2 | 3 | 2 | 3 |
| Pradipta (Data Engineering, Machine Learning & AI, Database) | 10 | 19 | 13 | 9 | 4 | 1 | 2 | 0 |
| Hisyam (DevOps, Cloud, Networking, Cybersecurity, IT Support) | 21 | 28 | 19 | 14 | 11 | 4 | 0 | 1 |
| Maulana (Programming Language, Mobile, QA, Enterprise Systems, Software Development) | 24 | 37 | 29 | 18 | 2 | 4 | 5 | 3 |
| **Total** | **92** | **150** | **79** | **98** | **23** | **22** | **11** | **9** |

Di split uji, galat terbanyak adalah skill FN yang tidak disebut eksplisit di teks tetapi disimpulkan
anotator (35 dari 92) dan skill FN karena alias belum ada di kamus (31). Keduanya menjelaskan recall
skill yang rendah: kamus hanya mengenal frasa yang sudah didaftarkan, dan sistem tidak menyimpulkan
skill dari konteks atau dari teknologi yang disebut. FP peran terutama berasal dari peran yang ditebak
dari domain dominan (9 di split uji, 7 di antaranya entri korpus primer yang tanpa judul), dan FP skill
dari alias yang tertangkap di konteks yang salah (8). Sebelas galat ditandai "gold perlu dikoreksi";
karena split uji beku, label gold tidak diubah dan kasus ini dicatat sebagai batas akurasi label.

**Rincian per anggota.**
- *Agil.* Galat terbanyak berupa skill yang tidak disebut eksplisit (29), terutama soft skill seperti
  Komunikasi (6) dan Kerja Sama Tim (3) yang disimpulkan dari tugas, serta Visualisasi Data yang
  disimpulkan dari Power BI atau Tableau. Salah cocok ada 10, misalnya "Data Analyst" tertangkap pada
  "Cost Data Analyst" yang tugasnya perencanaan anggaran.
- *Andie.* Hampir semua galat (28 dari 43) adalah skill yang disimpulkan dari teknologi web:
  Pengembangan Backend dari Node.js atau Laravel, Pengembangan Frontend dari React.js, dan Perancangan
  API dari REST API atau GraphQL. Tiga galat teknologi bukan masalah kamus: .NET dan Vue.js hanya ada
  di judul yang tidak dipindai ekstraktor, dan XML terpecah menjadi "XTM L".
- *Pradipta.* Galat paling sedikit (29) karena domain rekayasa data dan ML jarang muncul di sampel.
  Penyebab utamanya alias yang belum ada (13), misalnya "Data Operations Engineer" untuk Data Engineer,
  dan Manajemen Basis Data yang disimpulkan dari SQLite atau PostgreSQL.
- *Hisyam.* Porsi peran yang ditebak dari domain paling besar (11; 10 di antaranya entri primer tanpa
  judul), misalnya DevOps Engineer yang ditebak dari "CI/CD" atau "Git" dan IT Support Specialist dari
  "instalasi kabel network". Selebihnya alias yang belum ada (19) dan skill yang tidak disebut
  eksplisit (14), misalnya Dukungan Teknis (4).
- *Maulana.* Alias yang belum ada paling banyak (29), terutama skill umum yang ditulis dengan frasa
  beragam: Pengembangan Perangkat Lunak, Arsitektur Perangkat Lunak ("Software Design", "Design
  Patterns"), dan Optimasi Performa Aplikasi ("mengoptimalkan aplikasi"). Lima galat ditandai gold
  perlu dikoreksi, misalnya Pengembangan Full Stack yang disebut eksplisit tetapi tidak ada di gold.

**Keterbatasan anotasi.** Anotasi utama dilakukan sekali per entri, dan anotator kedua juga ikut
anotasi awal dan penyusunan aturan, sehingga kesepakatan mungkin sedikit lebih tinggi dari yang
sebenarnya. Split uji tidak pernah dipakai untuk menyetel kamus atau aturan.

**Kelengkapan kamus** (sudah terukur, kamus beku v2): 31,91% entri (3.098 dari 9.710) tidak
menghasilkan entitas. Per sumber: Mendeley 29,38%, Jobstreet 38,49%, workbook-Jobstreet 36,39%,
sedangkan daftar tag 0–2%. Entri
tanpa entitas didominasi kualifikasi pendidikan, deskripsi perusahaan, dan tanggung jawab umum,
sehingga tidak otomatis berarti kegagalan ekstraksi.

**Batas interpretasi.** Sampel uji berukuran 40 entri belum menjamin estimasi yang presisi per
kelas teknologi. Frekuensi adalah jumlah entri, bukan jumlah lowongan. Korpus portal didominasi
lowongan data dan web, sehingga tidak dapat diklaim mewakili seluruh pasar kerja IT Indonesia.

---

## Hasil Analisis Jaringan

Penulis bagian: Maulana. Angka berasal dari `reports/network/summary.json` pada graf kamus beku v2
(12 Desember 2026, impor Neo4j `75bd87253a232b1d`), `seed=42`, NetworkX 3.4.2, sesudah
`rsbp network --write-neo4j` dan `scripts/visualisasi_neo4j.py`.

### 4.x Hasil Analisis Jaringan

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

---

## Irisan Data & Bisnis (Agil)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/1-agil.md](irisan/1-agil.md).

### Profil kebutuhan peran irisan Data & Bisnis

**Data Analyst** ditetapkan pada 1.812 entri (17 di korpus primer): 1.704 dari judul, 2 dari sebutan di kalimat, dan 106 dari domain dominan. Peran ini membutuhkan domain Data Analytics dan Database. Skill intinya (frekuensi ≥ 21 dan proporsi ≥ 5%) adalah Analisis Data (444), Statistika (191), Komunikasi (148), Pelaporan Data (143), Visualisasi Data (127) dan Kerja Sama Tim (125). Teknologi yang paling sering disebut bersama peran ini: Microsoft Excel (150), SQL (142), Power BI (88), Tableau (76) dan Looker Studio (22); total 23 teknologi eksplisit dan 13 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Matplotlib, Google Sheets dan Metabase.

**Business Analyst** ditetapkan pada 75 entri (13 di korpus primer): 54 dari judul, 2 dari sebutan di kalimat, dan 19 dari domain dominan. Peran ini membutuhkan domain Business Analysis dan Project Management. Skill intinya (frekuensi ≥ 6 dan proporsi ≥ 5%) adalah Analisis Bisnis (20), Analisis Kebutuhan (19), Komunikasi (11), Analisis Proses Bisnis (10), Kerja Sama Tim (8), Manajemen Proyek (7), Metodologi Agile (7), Analisis Data (6), Bahasa Inggris (6), Pemodelan Sistem (6) dan Sistem ERP (6). Teknologi yang paling sering disebut bersama peran ini: Jira (4); total 1 teknologi eksplisit dan 8 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Arsitektur Perangkat Lunak, Statistika dan Microsoft Excel.

**Project Manager** ditetapkan pada 68 entri (5 di korpus primer): 53 dari judul, 3 dari sebutan di kalimat, dan 12 dari domain dominan. Peran ini membutuhkan domain Business Analysis dan Project Management. Skill intinya (frekuensi ≥ 5 dan proporsi ≥ 5%) adalah Manajemen Proyek (14), Metodologi Agile (14), Komunikasi (11), Kecerdasan Buatan (7), Pengembangan Perangkat Lunak (7), Kepemimpinan (5), Kerja Sama Tim (5) dan Pemecahan Masalah (5). Teknologi yang paling sering disebut bersama peran ini: Jira (1) dan Confluence (1); total 2 teknologi eksplisit dan 7 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): CSS, HTML dan MySQL.

**Data Annotator** ditetapkan pada 16 entri (0 di korpus primer): 16 dari judul, 0 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Machine Learning & AI. Skill intinya (frekuensi ≥ 6 dan proporsi ≥ 5%) adalah Anotasi Data (6) dan Kecerdasan Buatan (6). Tidak ada teknologi eksplisit; 25 teknologi hanya kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Machine Learning, Hugging Face dan Generative AI.

*Catatan: peran ini hanya 16 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

### Aturan R3 Skill inti

**Representasi.** Skill inti adalah skill yang frekuensi `REQUIRES_SKILL`-nya mencapai ambang absolut **dan** proporsinya terhadap jumlah entri peran mencapai ambang relatif (kueri `core_skill` di `cypher/10-inferensi.cypher`). Ambang dihitung per peran oleh `core_skill_threshold()`: frekuensi minimal = kuartil atas frekuensi skill peran itu, tetapi tidak kurang dari 3, dan proporsi minimal 5%.

**Alasan desain.** Uji sensitivitas (`docs/review/tinjauan-aturan-inferensi.md`) menunjukkan kuartil 0,70 dan 0,75 memberi skill inti yang identik untuk ke-23 peran (131 skill), sehingga ambang berada di wilayah stabil. Kuartil 0,80 memotong peran yang distribusinya datar (DevOps 13 → 7). Pada peran besar, proporsi yang menentukan (4% → 162, 6% → 106 skill). Batas minimal 5 membuang skill yang jelas inti pada peran kecil (Security Engineer tinggal 2).

**Validasi.** 33 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 33 dari 33 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T23, T28, T52, T57, T68.

**Contoh penjelasan.**

- *Mengapa Visualisasi Data (Skill) terkait peran Data Analyst?* R3 Skill inti ✓: Visualisasi Data muncul di 127 dari 1812 entri Data Analyst (7,0%), memenuhi ambang frekuensi ≥ 21 dan proporsi ≥ 5,0%, sehingga menjadi skill inti.
  Kalimat bukti (`GLI-799667ce-T`, tambahan): “['Perangkat Lunak **Visualisasi Data**', 'Google Sheets', 'Manajemen Database Sql Server', 'Microsoft Excel', 'Power BI']”
- *Mengapa Debugging (Skill) terkait peran Data Analyst?* R3 Skill inti ✗: Debugging bukan skill inti Data Analyst: frekuensi 0 < 21 dan proporsi 0,0% < 5,0%.

### Validasi: verifikasi label dan analisis galat

Agil memverifikasi 54 baris pemetaan label (teknologi + peran) ke nama baku kamus dan menganalisis 60 galat ekstraksi pada entitas domain atau peran miliknya (24 di split uji). Galat terbanyak berupa skill yang tidak disebut eksplisit (29), terutama soft skill seperti Komunikasi (6) dan Kerja Sama Tim (3) yang disimpulkan dari tugas, serta Visualisasi Data yang disimpulkan dari Power BI atau Tableau. Salah cocok ada 10, misalnya "Data Analyst" tertangkap pada "Cost Data Analyst" yang tugasnya perencanaan anggaran. Rekap seluruh anggota ada di subbab 3.8.

### Tanggung jawab lintas: Koordinator evaluasi

- Split evaluasi beku: 100 entri (60 dev, 40 test) di `data/annotation/split.csv`; tidak dibuat ulang dan tidak dipakai untuk menyetel kamus atau ambang.
- Anotasi: tim melabeli 100 entri dengan frasa bebas; 396 label unik dipetakan ke nama baku (115 langsung cocok, 281 diverifikasi kelima anggota, 18 diubah) menjadi label emas `data/annotation/anotasi_final.csv`.
- Kesepakatan (`eval-agreement`): 20 entri sampel dilabeli ulang oleh anotator kedua; F1 berpasangan technology 0,936, skill 0,641, peran 0,824.
- Skor (`eval-score`): precision/recall/F1 per jenis entitas, micro-average, per korpus (primer/tambahan), dan interval kepercayaan bootstrap 95% (1000 ulangan, seed 42, resampling per entri). Pada split uji micro-F1 0,685 (CI 0,573–0,757), technology 0,977, skill 0,525; korpus primer saja 0,444. Tabel lengkap di subbab 3.8.

---

## Irisan Web & Desain (Andie)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/2-andie.md](irisan/2-andie.md).

### Profil kebutuhan peran irisan Web & Desain

**Backend Developer** ditetapkan pada 960 entri (54 di korpus primer): 881 dari judul, 10 dari sebutan di kalimat, dan 69 dari domain dominan. Peran ini membutuhkan domain Backend, Database dan Programming Language. Skill intinya (frekuensi ≥ 26 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (160), Pengembangan Backend (154), Komunikasi (59), Pemrograman Berorientasi Objek (55) dan Manajemen Basis Data (50). Teknologi yang paling sering disebut bersama peran ini: Java (130), .NET (88), JavaScript (87), SQL (86) dan PHP (78); total 63 teknologi eksplisit dan 26 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): jQuery, MongoDB dan Hibernate.

**Frontend Developer** ditetapkan pada 504 entri (36 di korpus primer): 437 dari judul, 3 dari sebutan di kalimat, dan 64 dari domain dominan. Peran ini membutuhkan domain Frontend, Programming Language dan UI/UX Design. Skill intinya (frekuensi ≥ 9 dan proporsi ≥ 5%) adalah Pengembangan Frontend (95), Perancangan UI/UX (41), Pemrograman Web (36), Pengembangan Perangkat Lunak (36) dan Desain Responsif (26). Teknologi yang paling sering disebut bersama peran ini: JavaScript (126), React (116), HTML (114), CSS (113) dan Angular (43); total 32 teknologi eksplisit dan 23 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Laravel, AJAX dan Firebase.

**Full Stack Developer** ditetapkan pada 422 entri (1 di korpus primer): 420 dari judul, 2 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Backend, Database dan Frontend. Skill intinya (frekuensi ≥ 9 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (71), Pengembangan Frontend (62), Pengembangan Backend (58), Komunikasi (40), Pengembangan Full Stack (40) dan Pemrograman Web (25). Teknologi yang paling sering disebut bersama peran ini: HTML (52), CSS (46), React (42), MySQL (41) dan Laravel (33); total 46 teknologi eksplisit dan 36 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Bootstrap, CodeIgniter dan Hibernate.

**Web Developer** ditetapkan pada 337 entri (0 di korpus primer): 335 dari judul, 2 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Backend dan Frontend. Skill intinya (frekuensi ≥ 8 dan proporsi ≥ 5%) adalah Pemrograman Web (62), Pengembangan Perangkat Lunak (32), Pengembangan Frontend (24), Perancangan UI/UX (23), Komunikasi (22), Kerja Sama Tim (21) dan Pengembangan Backend (19). Teknologi yang paling sering disebut bersama peran ini: CSS (63), HTML (51), WordPress (30), Laravel (27) dan React (25); total 31 teknologi eksplisit dan 35 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Bootstrap, CodeIgniter dan AJAX.

**UI/UX Designer** ditetapkan pada 76 entri (12 di korpus primer): 44 dari judul, 2 dari sebutan di kalimat, dan 30 dari domain dominan. Peran ini membutuhkan domain UI/UX Design. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Perancangan UI/UX (37), Kerja Sama Tim (7) dan Komunikasi (6). Teknologi yang paling sering disebut bersama peran ini: Adobe Photoshop (22), Figma (13), Adobe Illustrator (11), Sketch (6) dan Adobe XD (4); total 6 teknologi eksplisit dan 2 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): JavaScript, WordPress dan HTML.

### Aturan R1 Pewarisan domain

**Representasi.** Teknologi mewarisi semua domain leluhurnya lewat `ISA*` (kueri `domain_inheritance`), dan skill lewat `PART_OF` lalu `ISA*`. Taksonomi bersifat DAG: teknologi multi-induk seperti Kotlin, Firebase, dan Splunk punya lebih dari satu jalur, dan semuanya dilaporkan.

**Alasan desain.** Gerbang `rsbp check-taxonomy` memastikan 0 siklus ISA dan 0 nama ganda antarlabel sebelum impor, karena siklus membuat `ISA*` tidak terbatas dan nama ganda membuat alias ambigu.

**Validasi.** 16 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 16 dari 16 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T04, T06, T09, T38, T39.

**Contoh penjelasan.**

- *Mengapa Laravel (Technology) terkait peran Backend Developer?* R1 Pewarisan domain ✓: Laravel diwarisi ke domain lewat rantai ISA: Laravel → Backend Framework → Backend → Software Development
  Kalimat bukti (`MEN-S0093`, primer): “Pengembangan API **Lavarel**”
- *Mengapa Kotlin (Technology) terkait peran Mobile Developer?* R1 Pewarisan domain ✓: Kotlin diwarisi ke domain lewat rantai ISA: Kotlin → Mobile Development → Software Development; Kotlin → Programming Language → Software Development
  Kalimat bukti (`MEN-S0112`, primer): “Membantu pengembangan aplikasi Android menggunakan **Kotlin**/Java”

### Validasi: verifikasi label dan analisis galat

Andie memverifikasi 57 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 43 galat ekstraksi pada entitas domain atau peran miliknya (13 di split uji). Hampir semua galat (28 dari 43) adalah skill yang disimpulkan dari teknologi web: Pengembangan Backend dari Node.js atau Laravel, Pengembangan Frontend dari React.js, dan Perancangan API dari REST API atau GraphQL. Tiga galat teknologi bukan masalah kamus: .NET dan Vue.js hanya ada di judul yang tidak dipindai ekstraktor, dan XML terpecah menjadi "XTM L". Rekap seluruh anggota ada di subbab 3.8.

### Tanggung jawab lintas: Gerbang `check-taxonomy`

- Dijalankan setiap kali kamus berubah dan sebelum impor. Hasil kamus beku v2: 55 domain, 294 teknologi, 90 skill, 23 peran, 1.606 alias, 351 relasi ISA, 0 siklus, dan 0 nama ganda antarlabel.
- Bentrok alias tertangkap gerbang ini saat perubahan v2: `antivirus` sudah alias Keamanan Informasi, sehingga teknologi Antivirus batal ditambah.

---

## Irisan Data Engineering & AI (Pradipta)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/3-pradipta.md](irisan/3-pradipta.md).

### Profil kebutuhan peran irisan Data Engineering & AI

**Data Engineer** ditetapkan pada 1.002 entri (2 di korpus primer): 980 dari judul, 2 dari sebutan di kalimat, dan 20 dari domain dominan. Peran ini membutuhkan domain Cloud Computing, Data Engineering dan Database. Skill intinya (frekuensi ≥ 20 dan proporsi ≥ 5%) adalah ETL & Pipeline Data (163), Analisis Data (93), Rekayasa Data (81), Data Warehousing (72), Kerja Sama Tim (68) dan Perancangan Basis Data (60). Teknologi yang paling sering disebut bersama peran ini: SQL (89), AWS (39), Apache Spark (33), Google Cloud Platform (31) dan Hadoop (29); total 38 teknologi eksplisit dan 11 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Amazon Redshift, Apache Hive dan Kafka.

**Data Scientist** ditetapkan pada 791 entri (0 di korpus primer): 788 dari judul, 3 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Data Analytics dan Machine Learning & AI. Skill intinya (frekuensi ≥ 14 dan proporsi ≥ 5%) adalah Analisis Data (116), Sains Data (86), Statistika (74), Machine Learning (69), Komunikasi (49) dan Kecerdasan Buatan (41). Teknologi yang paling sering disebut bersama peran ini: Power BI (17), Tableau (15), Scikit-learn (12), TensorFlow (11) dan PyTorch (11); total 19 teknologi eksplisit dan 26 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Microsoft Excel, Matplotlib dan Looker Studio.

**AI/ML Engineer** ditetapkan pada 616 entri (5 di korpus primer): 517 dari judul, 1 dari sebutan di kalimat, dan 98 dari domain dominan. Peran ini membutuhkan domain Machine Learning & AI dan Programming Language. Skill intinya (frekuensi ≥ 12 dan proporsi ≥ 5%) adalah Kecerdasan Buatan (230), Machine Learning (116), Kerja Sama Tim (52), Computer Vision (50), Deployment Aplikasi (42), Generative AI (34), Komunikasi (33) dan Analisis Data (31). Teknologi yang paling sering disebut bersama peran ini: Python (46), PyTorch (31), TensorFlow (30), Scikit-learn (18) dan Keras (11); total 30 teknologi eksplisit dan 22 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Keras, OpenAI API dan Apache Spark.

**Database Administrator** ditetapkan pada 54 entri (22 di korpus primer): 10 dari judul, 1 dari sebutan di kalimat, dan 43 dari domain dominan. Peran ini membutuhkan domain Database. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Manajemen Basis Data (26), Perancangan Basis Data (5) dan Basis Data NoSQL (4). Teknologi yang paling sering disebut bersama peran ini: SQL (16), MySQL (15), PostgreSQL (13), Microsoft SQL Server (9) dan Oracle Database (5); total 8 teknologi eksplisit dan 8 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Optimasi Query, Redis dan Jenkins.

*Catatan: peran ini hanya 54 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

### Aturan R5 Penetapan JobRole

**Representasi.** Peran ditetapkan per entri secara berurutan: pola judul lowongan (prioritas peran lalu pola terpanjang), sebutan peran eksplisit di kalimat (harus memuat kata benda peran), domain dominan dari entitas yang ditemukan, dan Unknown bila bukti tidak cukup atau domain dominan seri. Peran adalah hasil aturan, bukan ground truth.

**Alasan desain.** Tinjauan judul Unknown menambah enam pola (mis. `data architect`, `solutions architect`, typo `data analist`). Kasus negatif diuji: judul non-TI seperti "Admin Gudang" dan "Data Protection Officer" tetap Unknown.

**Validasi.** Sebaran metode penetapan untuk 9.710 entri dalam cakupan:

| Metode | Entri | Persen |
|---|---:|---:|
| Judul lowongan | 8.046 | 82,9% |
| Sebutan di kalimat | 69 | 0,7% |
| Domain dominan | 681 | 7,0% |
| Unknown | 914 | 9,4% |

Tes unit `tests/test_extract.py` memeriksa urutan prioritas, pola baru, dan kasus negatif (`test_review_v2_title_patterns`, `test_non_role_titles_give_no_role`). Perubahan v2 menurunkan Unknown dari 980 menjadi 914 tanpa mengubah peran entri split test mana pun.

**Contoh penjelasan.**

- *Apa kebutuhan peran Data Engineer, dan mengapa?* R5 Penetapan JobRole ✓: 1002 entri ditetapkan ke Data Engineer: 980 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat.
- *Apa kebutuhan peran Database Administrator, dan mengapa?* R5 Penetapan JobRole ✓: 54 entri ditetapkan ke Database Administrator: 43 dari domain dominan dari entitas yang ditemukan, 10 dari judul lowongan, 1 dari sebutan peran di kalimat.

### Validasi: verifikasi label dan analisis galat

Pradipta memverifikasi 57 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 29 galat ekstraksi pada entitas domain atau peran miliknya (10 di split uji). Galat paling sedikit (29) karena domain rekayasa data dan ML jarang muncul di sampel. Penyebab utamanya alias yang belum ada (13), misalnya "Data Operations Engineer" untuk Data Engineer, dan Manajemen Basis Data yang disimpulkan dari SQLite atau PostgreSQL. Rekap seluruh anggota ada di subbab 3.8.

### Tanggung jawab lintas: Pembekuan kamus dan ekstraksi

- Kamus dibekukan setelah perubahan v2 (`scripts/perubahan_kamus_irisan.py`, idempoten). Versi impor Neo4j yang sesuai adalah `75bd87253a232b1d`.
- Cakupan ekstraksi: 31,91% entri tanpa entitas (primer 29,38%), 914 entri Unknown (425 di korpus primer). Urutan baris `edges.csv` deterministik, sehingga data yang sama selalu menghasilkan versi impor yang sama.

---

## Irisan Infrastruktur & Keamanan (Hisyam)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/4-hisyam.md](irisan/4-hisyam.md).

### Profil kebutuhan peran irisan Infrastruktur & Keamanan

**DevOps Engineer** ditetapkan pada 56 entri (27 di korpus primer): 23 dari judul, 0 dari sebutan di kalimat, dan 33 dari domain dominan. Peran ini membutuhkan domain Cloud Computing dan DevOps. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Monitoring Sistem (10), CI/CD (9), Deployment Aplikasi (9), Pengembangan Perangkat Lunak (9), Praktik DevOps (8), Komunikasi (7), Troubleshooting (4), Containerization (3), Dokumentasi Teknis (3), Keamanan Informasi (3), Kerja Sama Tim (3), Pemecahan Masalah (3) dan Pengujian Otomatis (3). Teknologi yang paling sering disebut bersama peran ini: Git (9), Docker (8), AWS (4), Google Cloud Platform (3) dan Jenkins (3); total 12 teknologi eksplisit dan 23 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Kubernetes, Microsoft Azure dan Komputasi Awan.

*Catatan: peran ini hanya 56 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**Cloud Engineer** ditetapkan pada 17 entri (3 di korpus primer): 13 dari judul, 0 dari sebutan di kalimat, dan 4 dari domain dominan. Peran ini membutuhkan domain Cloud Computing dan DevOps. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Komunikasi (6), Komputasi Awan (5) dan Bahasa Inggris (3). Teknologi yang paling sering disebut bersama peran ini: AWS (4), Google Cloud Platform (3), Microsoft Azure (3), Kubernetes (2) dan Grafana (1); total 6 teknologi eksplisit dan 29 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Kubernetes, Google BigQuery dan Docker.

*Catatan: peran ini hanya 17 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**Security Engineer** ditetapkan pada 59 entri (14 di korpus primer): 39 dari judul, 0 dari sebutan di kalimat, dan 20 dari domain dominan. Peran ini membutuhkan domain Cybersecurity dan Networking & System Administration. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Keamanan Informasi (24), Analisis Data (10), Deployment Aplikasi (4), Code Review (3), Kecerdasan Buatan (3) dan Manajemen Basis Data (3). Teknologi yang paling sering disebut bersama peran ini: SIEM (4), Firewall (2), ISO 27001 (1) dan Splunk (1); total 4 teknologi eksplisit dan 24 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Arsitektur Microservices, Optimasi Performa Aplikasi dan Pengujian Perangkat Lunak.

*Catatan: peran ini hanya 59 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**Network & System Administrator** ditetapkan pada 66 entri (28 di korpus primer): 28 dari judul, 0 dari sebutan di kalimat, dan 38 dari domain dominan. Peran ini membutuhkan domain Networking & System Administration. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Administrasi Jaringan (22), Administrasi Server (12), Troubleshooting (10), Komunikasi (8), Pemeliharaan Aplikasi (6), Keamanan Informasi (5) dan Internet of Things (4). Teknologi yang paling sering disebut bersama peran ini: Linux (13), Windows Server (7), LAN/WAN (7), Cisco (2) dan DNS (2); total 11 teknologi eksplisit dan 8 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Instalasi Perangkat, Pemecahan Masalah dan Kemauan Belajar.

**IT Support Specialist** ditetapkan pada 84 entri (74 di korpus primer): 3 dari judul, 7 dari sebutan di kalimat, dan 74 dari domain dominan. Peran ini membutuhkan domain IT Support dan Networking & System Administration. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Instalasi Perangkat (47), Troubleshooting (23), Dukungan Teknis (21) dan Pemeliharaan Aplikasi (10). Teknologi yang paling sering disebut bersama peran ini: Windows Server (2), Linux (1) dan Unix (1); total 3 teknologi eksplisit dan 16 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): JavaScript, jQuery dan PHP.

### Aturan R2 Teknologi implisit

**Representasi.** Teknologi yang berada di bawah domain yang dibutuhkan peran (`REQUIRES_DOMAIN` ← `ISA*`) disimpulkan terkait peran itu (kueri `implicit_technology`). Statusnya **eksplisit** bila pernah disebut bersama peran (`USES_TECH`), atau **kandidat** bila hanya dari taksonomi.

**Alasan desain.** Kandidat tidak dibatasi jumlahnya di aturan karena aturan ini memang menghasilkan *ruang* teknologi domain. Batasnya ada di pelaporan: kandidat tidak pernah disebut kebutuhan pasti. Kueri uji kini bisa mengharapkan status (`eksplisit`/`kandidat`), sehingga kandidat yang lolos sebagai kebutuhan akan gagal.

**Validasi.** 20 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 20 dari 20 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T12, T13, T15, T17, T21, T43, T46, T49.

**Contoh penjelasan.**

- *Mengapa Docker (Technology) terkait peran DevOps Engineer?* R2 Teknologi implisit ✓: Docker berada di bawah domain DevOps yang dibutuhkan DevOps Engineer (Docker → Container & Orchestration → DevOps) DAN disebut bersama peran ini di 8 entri, sehingga berstatus eksplisit.
  Kalimat bukti (`MEN-S0102`, primer): “Deployment menggunakan **Docker** AWS Ecosystem”
- *Mengapa Mercurial (Technology) terkait peran DevOps Engineer?* R2 Teknologi implisit ✓: Mercurial hanya disimpulkan dari taksonomi (Mercurial → Version Control → DevOps): domainnya dibutuhkan DevOps Engineer, tetapi Mercurial tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti.

### Validasi: verifikasi label dan analisis galat

Hisyam memverifikasi 57 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 49 galat ekstraksi pada entitas domain atau peran miliknya (21 di split uji). Porsi peran yang ditebak dari domain paling besar (11; 10 di antaranya entri primer tanpa judul), misalnya DevOps Engineer yang ditebak dari "CI/CD" atau "Git" dan IT Support Specialist dari "instalasi kabel network". Selebihnya alias yang belum ada (19) dan skill yang tidak disebut eksplisit (14), misalnya Dukungan Teknis (4). Rekap seluruh anggota ada di subbab 3.8.

### Tanggung jawab lintas: Impor Neo4j

- Impor idempoten (MERGE berdasarkan identitas lalu SET agregat). Impor kedua dengan data sama menghapus 0 relasi basi dan menghasilkan versi sama.
- Isi graf: Domain 55, JobRole 23, Skill 90, Technology 294. Relasi: CO_OCCURS_WITH 10.087, ISA 351, PART_OF 90, REQUIRES_DOMAIN 46, REQUIRES_SKILL 988, USES_TECH 1.395.
- Pemeriksaan keutuhan: 0 node ganda, 0 label atau relasi di luar skema, 0 siklus ISA, 0 self-loop CO_OCCURS_WITH, dan 0 node terisolasi.
- `rsbp infer`: 113/113 kueri uji lolos di Neo4j, 0 beda dengan cermin Python.

---

## Irisan Rekayasa PL & Enterprise (Maulana)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/5-maulana.md](irisan/5-maulana.md).

### Profil kebutuhan peran irisan Rekayasa PL & Enterprise

**Software Engineer** ditetapkan pada 912 entri (5 di korpus primer): 887 dari judul, 25 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Backend, Database dan Programming Language. Skill intinya (frekuensi ≥ 15 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (186), Komunikasi (87), Kerja Sama Tim (55), Pemecahan Masalah (47) dan Pemrograman Berorientasi Objek (46). Teknologi yang paling sering disebut bersama peran ini: JavaScript (100), Java (80), SQL (65), PHP (65) dan C# (56); total 59 teknologi eksplisit dan 30 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Bootstrap, Vue.js dan CodeIgniter.

**Mobile Developer** ditetapkan pada 401 entri (10 di korpus primer): 380 dari judul, 3 dari sebutan di kalimat, dan 18 dari domain dominan. Peran ini membutuhkan domain Mobile Development dan Programming Language. Skill intinya (frekuensi ≥ 9 dan proporsi ≥ 5%) adalah Pengembangan Aplikasi Mobile (85) dan Pengembangan Perangkat Lunak (65). Teknologi yang paling sering disebut bersama peran ini: Android (67), iOS (46), Java (39), Flutter (30) dan Kotlin (29); total 22 teknologi eksplisit dan 15 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Objective-C, jQuery dan XML.

**QA Engineer** ditetapkan pada 51 entri (16 di korpus primer): 26 dari judul, 1 dari sebutan di kalimat, dan 24 dari domain dominan. Peran ini membutuhkan domain Quality Assurance. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Pengujian Perangkat Lunak (19), Penyusunan Test Case (15), Komunikasi (5), Pengujian Otomatis (4), Debugging (3), Dokumentasi Teknis (3), Pemeliharaan Aplikasi (3) dan Pengembangan Perangkat Lunak (3). Teknologi yang paling sering disebut bersama peran ini: Appium (2), Postman (1), Selenium (1), Mockito (1) dan Cucumber (1); total 7 teknologi eksplisit dan 10 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Troubleshooting, Code Review dan Clean Code.

*Catatan: peran ini hanya 51 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**ERP Developer** ditetapkan pada 171 entri (7 di korpus primer): 162 dari judul, 0 dari sebutan di kalimat, dan 9 dari domain dominan. Peran ini membutuhkan domain Backend dan Enterprise Systems. Skill intinya (frekuensi ≥ 4 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (19), Sistem ERP (18) dan Komunikasi (12). Teknologi yang paling sering disebut bersama peran ini: Odoo (17), Salesforce (16), SAP (7), ABAP (6) dan Laravel (4); total 12 teknologi eksplisit dan 41 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): jQuery, MySQL dan CodeIgniter.

**IT Consultant** ditetapkan pada 246 entri (0 di korpus primer): 246 dari judul, 0 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Business Analysis dan Enterprise Systems. Skill intinya (frekuensi ≥ 5 dan proporsi ≥ 5%) adalah Analisis Data (36), Kecerdasan Buatan (36), Komunikasi (26) dan Kerja Sama Tim (15). Teknologi yang paling sering disebut bersama peran ini: SAP (2) dan Microsoft Dynamics (1); total 2 teknologi eksplisit dan 5 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Amazon Redshift, Google Cloud Platform dan Google BigQuery.

### Aturan R4 Skill pelengkap

**Representasi.** Calon pelengkap adalah entitas yang `CO_OCCURS_WITH` (bobot ≥ 3) dengan kebutuhan kuat peran tetapi belum menjadi kebutuhan kuat itu sendiri. Skornya jumlah **NPMI** (*normalized pointwise mutual information*) terhadap **lima pemicu terkuat**, yaitu persis pemicu yang ditampilkan sebagai alasan: `NPMI = ln(lift)/ln(N/w)`, dengan `lift = w·N/(f_x·f_y)` dan N jumlah entri dalam cakupan (parameter `$total_entries`). Nilai per pemicu berada di [−1, 1].

**Alasan desain.** Dengan bobot mentah, skill generik (hub) seperti Analisis Data dan Pengembangan Perangkat Lunak menjadi pelengkap teratas di banyak peran. Jumlah lift menghilangkan hub, tetapi memihak entitas langka yang ikut di daftar tag panjang: AJAX (21 entri) menjadi pelengkap nomor satu di empat peran web karena entri yang sama terhitung ulang untuk 19 pemicu (efek AJAX). NPMI membagi ln(lift) dengan ln(N/w), sehingga pasangan dengan sedikit entri bersama tidak mendominasi. Menjumlahkan semua pemicu ganti memihak dukungan luas (Objective-C turun ke #30 untuk Mobile Developer), maka hanya lima pemicu terkuat yang dijumlahkan; angka lima sama dengan jumlah alasan yang memang ditampilkan, sehingga skor bisa diperiksa dengan tangan. Hasilnya: AJAX tidak lagi nomor satu di peran mana pun, tetapi tetap pelengkap peran web. Perbandingan delapan cara penilaian ada di `docs/review/tinjauan-aturan-inferensi.md`. Batasan yang tersisa: co-occurrence dihitung untuk seluruh korpus, bukan per peran (IT Support Specialist dan UI/UX Designer mendapat pelengkap web).

**Validasi.** 5 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 5 dari 5 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T30, T111, T112.
Pada aturan lama (bobot mentah) T111 dan T112 gagal: Analisis Data dan Pengembangan Perangkat Lunak menjadi pelengkap Backend Developer dan Data Analyst.

**Contoh penjelasan.**

- *Mengapa Matplotlib (Technology) terkait peran Data Analyst?* R4 Skill pelengkap ✓: Matplotlib berasosiasi kuat dengan kebutuhan kuat Data Analyst (R, Tableau, Power BI, Visualisasi Data, Python): jumlah NPMI 5 pemicu terkuat itu 2,3 (dari 8 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap.
  Kalimat bukti (`JST-76852754-S12`, tambahan): “strong programming skills in python, including experience with libraries such as pandas, numpy, and **matplotlib**.”
- *Mengapa Analisis Data (Skill) terkait peran Backend Developer?* R4 Skill pelengkap ✗: Analisis Data tidak masuk 10 pelengkap teratas Backend Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah.

### Validasi: verifikasi label dan analisis galat

Maulana memverifikasi 56 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 61 galat ekstraksi pada entitas domain atau peran miliknya (24 di split uji). Alias yang belum ada paling banyak (29), terutama skill umum yang ditulis dengan frasa beragam: Pengembangan Perangkat Lunak, Arsitektur Perangkat Lunak ("Software Design", "Design Patterns"), dan Optimasi Performa Aplikasi ("mengoptimalkan aplikasi"). Lima galat ditandai gold perlu dikoreksi, misalnya Pengembangan Full Stack yang disebut eksplisit tetapi tidak ada di gold. Rekap seluruh anggota ada di subbab 3.8.

### Tanggung jawab lintas: Analisis jaringan

- Graf Skill/Technology tidak berarah, gabungan: 354 simpul, 10.087 relasi, densitas 0,1614, 6 komunitas Louvain (seed 42), modularity 0,249. Stabilitas antar-seed 0–9: rata-rata kesepakatan pasangan 0,877 (minimum 0,775).
- Primer saja: 140 simpul, 345 relasi, 27 komunitas, modularity 0,546; 17 simpul terisolasi. Irisan 10 teratas dengan gabungan: degree 5, PageRank 3, betweenness 2.
- PageRank tertinggi (gabungan): JavaScript, Pengembangan Perangkat Lunak, SQL, Komunikasi dan Python. Betweenness tertinggi: Komunikasi, SQL, Python, Java dan Pengembangan Perangkat Lunak.

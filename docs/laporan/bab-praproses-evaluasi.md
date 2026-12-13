# Draf Bab — Pengumpulan, Pra-pemrosesan Data, dan Evaluasi

Penulis bagian: Agil Lukman Hakim Muchdi (5025241037). Angka diambil dari keluaran pipeline
7 Desember 2026 (`reports/preprocess/summary.json`, `reports/extraction/summary.json`).
Hasil evaluasi ekstraksi (3.8) diisi 13 Desember 2026 dari `reports/evaluation/`.

## 3.2 Pengumpulan Data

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

## 3.2.1 Pra-pemrosesan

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

## 3.3 (bagian) Kamus Technology

Kamus Technology (`resource/dictionaries/technology.csv`) berisi **294 teknologi** (kamus beku v2, 12 Des 2026) dengan nama
baku, daftar alias, dan satu atau dua kategori induk (`ISA`) pada taksonomi domain. Contohnya,
`JS`, `Javascript`, dan `Java Script` dinormalisasi menjadi **JavaScript**, sedangkan `Lavarel`
menjadi **Laravel**. Alias pendek yang ambigu (Go, R, C) hanya diterima bila muncul sebagai item
daftar bahasa pemrograman.

Kamus disusun bertahap. Daftar awal berasal dari pengetahuan domain, lalu diperluas dengan
menelaah tag dan kata berfrekuensi tinggi yang belum terpetakan **hanya pada data di luar split
uji**. Perluasan ini menambah 52 teknologi dan menaikkan jumlah penyebutan Technology dari 9.148
menjadi 9.511. Alias generik yang tidak menyebut alat spesifik (mis. "spreadsheet") dihapus.

## 3.8 Rancangan dan Hasil Evaluasi Ekstraksi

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

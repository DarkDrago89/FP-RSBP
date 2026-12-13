# Draf Bab — Pengumpulan, Pra-pemrosesan Data, dan Evaluasi

Penulis bagian: Agil Lukman Hakim Muchdi (5025241037). Angka diambil dari keluaran pipeline
7 Desember 2026 (`reports/preprocess/summary.json`, `reports/extraction/summary.json`).
Bagian bertanda **[ISI SETELAH ANOTASI]** diisi pada Minggu 2.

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

**Anotasi.** Dua anotator yang tidak menulis aturan ekstraksi melabeli entri secara mandiri,
mengikuti pedoman tertulis: nama baku per entri, peran hanya jika eksplisit, dan entitas di luar
kamus dicatat terpisah. Kesepakatan antar-anotator diukur dengan F1 berpasangan per jenis
label. Perbedaan diselesaikan melalui diskusi sebelum label final dipakai.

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
| Technology | [ISI SETELAH ANOTASI] | | |
| Skill | [ISI SETELAH ANOTASI] | | |
| Micro-average entitas | [ISI SETELAH ANOTASI] | | |

Interval bootstrap 95% micro-F1: [ISI SETELAH ANOTASI].

| Korpus | Technology F1 | Skill F1 | Micro-F1 |
| --- | ---: | ---: | ---: |
| primer (n = 20) | [ISI SETELAH ANOTASI] | | |
| tambahan (n = 20) | [ISI SETELAH ANOTASI] | | |

| Kesepakatan anotator (F1 berpasangan) | Technology | Skill | Peran |
| --- | ---: | ---: | ---: |
| Sebelum adjudikasi | [ISI] | [ISI] | [ISI] |

**Kelengkapan kamus** (sudah terukur, kamus beku v2): 31,91% entri (3.098 dari 9.710) tidak
menghasilkan entitas. Per sumber: Mendeley 29,38%, Jobstreet 38,49%, workbook-Jobstreet 36,39%,
sedangkan daftar tag 0–2%. Entri
tanpa entitas didominasi kualifikasi pendidikan, deskripsi perusahaan, dan tanggung jawab umum,
sehingga tidak otomatis berarti kegagalan ekstraksi.

**Batas interpretasi.** Sampel uji berukuran 40 entri belum menjamin estimasi yang presisi per
kelas teknologi. Frekuensi adalah jumlah entri, bukan jumlah lowongan. Korpus portal didominasi
lowongan data dan web, sehingga tidak dapat diklaim mewakili seluruh pasar kerja IT Indonesia.

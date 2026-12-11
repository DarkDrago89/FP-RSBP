# Tinjauan Minggu 1 — Agil (7 Desember 2026)

Semua tinjauan memakai entri **di luar split test** (40 entri test tidak dilihat). Split
evaluasi tetap beku dan tetap utuh 100/100 sesudah perubahan di bawah.

## 1. Pemeriksaan angka

| Cek | Hasil |
| --- | --- |
| `rsbp audit` Mendeley | 776 kalimat, 259 kelompok posting, 66 baris berflag — sesuai |
| Lowongan unik per sumber | Mendeley 776, Glints 315, Jobstreet 329, workbook 2.307 — sesuai |
| Duplikat dibuang | 550 lowongan (URL, baris identik, deskripsi identik; 4.277 baris dibaca − 3.727 unik) — sesuai |

## 2. Keputusan cakupan (lowongan non-IT)

**Tinjauan 494 lowongan yang dikeluarkan: SETUJU.** Semuanya memang non-IT:

| Kelompok | Lowongan |
| --- | ---: |
| Desain grafis/kreatif (graphic, creative, visual, motion, illustrator) | 224 |
| Pemasaran/penjualan/iklan (digital marketing, advertiser, sales, content) | 176 |
| Fashion/interior/lighting/footwear | 57 |
| Admin/entri data/pengumpulan data | 53 |
| Lainnya (keuangan, gudang, kurir, HSE, teknisi, drafter, riset politik) | 10 |
| **Total sesudah tinjauan** | **520** |

Kasus batas yang tetap dikeluarkan: 4 "Visual Designer". Satu di antaranya bertag UI Design,
tetapi tiga lainnya murni grafis, jadi aturan judul dipertahankan supaya konsisten. Ada juga
"Digital Admin" (tag Digital Marketing).

**Tinjauan arah sebaliknya (lowongan yang LOLOS):** 278 lowongan lolos tanpa peran terdeteksi
dari judul. Dari situ ditemukan **26 lowongan non-IT yang bocor** sehingga aturan diperketat di
`src/rsbp/preprocess.py`:

- Pengecualian biasa (masih dikalahkan kata kunci IT): `entry data`, `staff warehouse`,
  `staff finance`, `finance strategic`, `surveyor`, `data collect…`, `promo specialist`, `politik`,
  serta judul generik `Designer`/`Digital Designer` (isinya Photoshop/Illustrator/Canva).
- Pengecualian **keras** (berlaku walau ada kata IT): `footwear`, `kurir/courier`, `drafter`,
  `HSE/health safety`, `electrical technician`. Contoh: "Footwear **Developer** Staff" dan
  "Mechanical & Electrical **Technician Data Center**".
- Yang sengaja **tetap masuk**: Data Warehouse Engineer/Supervisor/Developer, Data Analyst (Finance),
  IT Solution Engineer – Finance Systems. Semuanya dikunci oleh tes `test_scope_review_rules`.

Dampak: entri dalam cakupan 9.740 → **9.710**. Tidak ada entri split yang terdampak.

## 3. Perubahan kamus Technology

Skrip yang dapat diulang: `scripts/perubahan_kamus_technology.py`. Bukti kandidat ada di
`reports/review/` (`scripts/review_kamus.py`).

| Ukuran | Sebelum | Sesudah |
| --- | ---: | ---: |
| Teknologi di kamus | 235 | **287** (+52) |
| Alias unik (Skill+Technology) | ±1.350 | 1.497 |
| Penyebutan Technology di korpus | 9.148 | **9.511** (+363) |
| Teknologi yang muncul di korpus | 205 | **257** |
| Entri tanpa entitas | 32,72% | 32,43% |
| Validasi taksonomi | 0 siklus, 0 alias bentrok | 0 siklus, 0 alias bentrok |

Perubahan utama:

- **52 teknologi baru** dari tag yang belum terpetakan, misalnya Struts, MyBatis, Quarkus,
  Entity Framework, CakePHP, SAPUI5, D3.js, Cordova, OData, AJAX, Apache Camel, WebLogic, Maven,
  Mockito, Mocha, Keycloak, ISO 27001, Crashlytics, PRTG, SharePoint, Pegasystems, Klipfolio,
  Redash, Dask, Impala, Azure Synapse, Microsoft Fabric, Kinesis, Streamlit, MLflow, Gemini, Llama.
- **Artefak scraping** huruf terpisah: `SOA P`, `XM L`, `JSO N`, `JAV A`, `JS P`, `NE T`,
  `AI X`, `MA C OS`, `D B2`, `Rest A Pls`, `C I Framework`, `Mongo D B`.
- **Typo**: `Hibernete`, `mybaitis`, `qlickview`, `graphsql`, `boostrap`, `scsss`, `azura synapse`.
- **Presisi**: `sc sas` kini terbaca Sass (sebelumnya SAS statistik). `Apache Camel` tidak lagi
  terbaca web server Apache. `spreadsheet` generik **dihapus** dari Google Sheets karena tidak
  menyebut alat spesifik (hanya `google spreadsheet` yang tetap).

## 4. Serah-terima

### Ke Pradipta (batas pembekuan Kamis 10 Des)

Berkas: `resource/dictionaries/technology.csv` dan `src/rsbp/preprocess.py` dari folder ini
(atau jalankan kedua skrip `scripts/` di repo utama).

Temuan yang masuk wilayah `extract.py`/`jobrole.csv`:

1. **Typo judul peran** yang lolos tanpa peran: `Data Analist` (3), `Data Anlyst`, `Data Analys`,
   `Data Analitics`, `DATA SUPPORT/DATA ANALIST`, `Data Sciene Engineer`, `Analisis Data Operasional`.
   Saran: tambah pola di Data Analyst/Data Scientist.
2. **Peran IT tanpa pola**: Software Architect, Technical Lead, Principal Engineer, MS Engineer,
   Web Administrator, IT Development Staff, Application Support, Data Architect, Data Governance,
   Data Steward, Master Data Management, Data Center Engineer/Operation.
3. **Konteks negatif** (penolakan alias) yang belum bisa diatasi lewat kamus:
   `SAP` dalam "Statutory Accounting Principles (SAP)", "swift **momentum**", "a **sketch** of",
   `lan` dalam "land, nature (lan)", dan `sas` sesudah `scss`/`css`. Semuanya kasus tunggal, tapi
   sebaiknya ditambah ke `NEGATIVE_FOLLOW` atau aturan konteks.
4. `Apache. NET` dan `Js. NET` (titik lalu spasi) tidak bisa ditangkap sebagai .NET tanpa
   aturan khusus. Tidak saya ubah karena risiko salah tangkap "net".

### Ke Andie (kamus Skill)

Konsep yang sering muncul sebagai tag tetapi **bukan** alat bernama, sehingga tempatnya di Skill:
`Databases` (83 entri), `Data Engineering` (42), `NoSQL` (26), `Model-View-Controller (MVC)` (21),
`Relational Databases`/`RDBMS` (22), `DevOps` (11), `Data Architecture` (10), `Data Structures` (10),
`MVVM` (6), `IoT` (6), `Algorithms` (5), `Distributed Systems` (5), `OLAP`/`Data Cubes`, serta
"spreadsheet" generik.

## 5. Paket anotasi

- `data/annotation/anotasi_A.csv` (Andie) dan `anotasi_B.csv` (Maulana): 100 baris, kolom label kosong.
- Pesan siap kirim: `docs/evaluasi/pesan-untuk-anotator.md` (belum dikirim).
- Alat baru: `rsbp eval-validate --file …` (cek nama baku dan baris hilang, plus saran nama
  terdekat) dan `rsbp eval-adjudicate` (gabung A+B; baris yang sepakat terisi, yang beda ditandai DISKUSI).

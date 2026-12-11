# Tinjauan Kamus Skill, Domain, dan Taksonomi — bagian Andie (11 Desember 2026)

Dikerjakan atas permintaan Agil. Semua tinjauan memakai entri **di luar split test**. Kandidat
berasal dari tag yang masih tak terpetakan **sesudah** kamus Technology Agil diperluas, sehingga
tidak ada kerja ganda dengan kamus Technology.

## 1. Validasi taksonomi

| Cek | Hasil |
| --- | --- |
| `rsbp check-taxonomy` (kamus gabungan) | 55 domain (6/19/30), 287 teknologi, 89 skill, 23 peran, 1.579 alias |
| Siklus `ISA` | **0** |
| Alias yang menunjuk dua entitas | **0** |
| Nama sama di dua label | **0** |
| Rantai `ISA` teknologi (3 langkah / 2 langkah) | 248 / 39 |
| Tes `test_taxonomy` dan tes lain di folder ini | 11 lulus |

## 2. Keputusan penempatan domain yang bisa diperdebatkan

Ketiganya **dipertahankan**. Alasannya didasarkan pada cara taksonomi dipakai oleh aturan
inferensi Hisyam:

| Domain | Induk sekarang | Alternatif | Keputusan dan alasan |
| --- | --- | --- | --- |
| Database | Data & AI | Software Development | **Tetap.** Semua peran yang butuh basis data (Backend, Full Stack, Software Engineer, Data Analyst, Data Engineer, DBA) menunjuk Database langsung lewat `REQUIRES_DOMAIN`. Jadi induknya tidak mengubah hasil teknologi implisit, dan memindahkannya hanya memindahkan masalah ke sisi peran data. |
| CMS | Backend | Frontend / domain sendiri | **Tetap.** WordPress, Drupal, Joomla, Magento, dan sejenisnya dijalankan di sisi server. Web Developer (Backend + Frontend) tetap menerima CMS sebagai kandidat, sesuai pola judul "WordPress developer". |
| Office Tool | Professional Skills (level 2) | Data Analytics | **Tetap.** Isinya suite perkantoran umum (Microsoft Office, Google Workspace, SharePoint). Excel dan Google Sheets sudah punya kategori sendiri (Spreadsheet Tool di bawah Data Analytics). |

Keputusan ini perlu **disahkan tim** di rapat, karena memengaruhi inferensi (Hisyam) dan label
komunitas (Maulana).

## 3. Perubahan kamus Skill (80 → 89)

Skrip yang dapat diulang (idempoten): `scripts/perubahan_kamus_skill.py`. Diff lengkap ada di
`serah-terima/skill.csv.diff`.

**9 skill baru** (dengan alias Indonesia dan Inggris): Rekayasa Data, Basis Data Relasional, Basis
Data NoSQL, Struktur Data dan Algoritma, Pola Arsitektur MVC/MVVM, Praktik DevOps, Internet of
Things, Optimasi Mesin Pencari, Pengolahan Spreadsheet.

**Alias tambahan untuk 13 skill lama**, misalnya `databases` → Manajemen Basis Data,
`system development`/`pengembangan sistem` → Pengembangan Perangkat Lunak, `product requirements`
→ Analisis Kebutuhan, `web design` → Perancangan UI/UX, `olap`/`data cubes` → Data Warehousing.

**Alias yang dicoba lalu dibuang setelah dicek konteksnya**: `algorithms`/`algoritma` (85
penyebutan). Di konteks ML artinya algoritma model ("statistical models and algorithms"), bukan
kemampuan struktur data. `data structure`/`struktur data` tunggal juga dibuang karena sering berarti
skema data. Yang tersisa hanya bentuk yang jelas: `data structures`, `data structures and algorithms`.

**Kandidat yang sengaja tidak dimasukkan**:
- Computer Science, Computer Engineering, Information Technology: bidang pendidikan, bukan skill.
- Extract dan Transform: pecahan tag "Extract, Transform, Load (ETL)" yang sudah terpetakan lewat `etl`.
- Functionality, Stack, Reliability, Administration, Automation, Optimization: terlalu generik.
- Query Writing: wilayah kamus Technology (SQL).

## 4. Dampak (kamus gabungan, 9.710 entri yang sama)

| Ukuran | Kamus Agil saja | + kamus Andie |
| --- | ---: | ---: |
| Penyebutan Skill | 12.453 | **13.391** |
| Skill yang muncul di korpus | 80 dari 80 | **89 dari 89** |
| Entri tanpa entitas (gabungan) | 32,43% | **31,47%** |
| Entri tanpa entitas (Mendeley, primer) | 30,41% | **29,25%** |
| Entri tanpa entitas (Jobstreet) | 39,18% | 37,63% |
| `REQUIRES_SKILL` | 898 | 975 |
| `CO_OCCURS_WITH` | 9.228 | 10.044 |
| Peran `Unknown` | 996 | 980 |

## 5. Ketergantungan yang perlu diketahui Pradipta

Skill **Pengolahan Spreadsheet** memakai alias `spreadsheet`/`spreadsheets`, yang oleh Agil sudah
**dihapus** dari Google Sheets. Karena itu kamus Skill Andie **harus dibekukan bersama**
`technology.csv` versi Agil. Dengan `technology.csv` versi lama, validator menolak dua alias
bentrok. Folder ini sudah memakai `technology.csv` versi Agil sebagai berkas pendukung.

## 6. Yang tidak bisa dikerjakan tanpa Andie

- **Anotator A** (`anotasi_A.csv`, 100 entri) harus diisi Andie sendiri. Label emas wajib berasal
  dari manusia yang independen.
- Ikut rapat adjudikasi pada Minggu 2.

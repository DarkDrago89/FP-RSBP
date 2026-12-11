# Analisis proposal dan resource

Tanggal pemeriksaan: 29 November 2026. Proposal dibaca lengkap, 14 halaman.
Angka terukur dan SHA-256 seluruh tabel tersedia di [resource-profile.json](resource-profile.json).
Berkas mentah yang sudah ada tidak diubah.

## Kesesuaian dengan proposal

Proposal meminta semantic network kebutuhan skill IT Indonesia: ekstraksi berbasis aturan,
normalisasi alias, empat label node (`JobRole`, `Domain`, `Skill`, `Technology`), enam relasi,
inferensi Cypher, centrality, Louvain, serta evaluasi manual.
Batasan bagian 1.5 mengecualikan deep learning, tambahan korpus portal lain, dan UI aplikasi.
Semantic network di sini berarti konsep dan hubungan bermakna; embedding bukan prasyarat.

## Inventaris dan keputusan pemakaian

| Resource | Temuan terukur | Pemakaian |
| --- | --- | --- |
| `resource/codebook_english.xlsx` | 6 sheet dokumentasi, bukan tabel lowongan | Dokumentasi pendukung; identik byte demi byte dengan codebook Mendeley v3 |
| `resource/Dataset_Web Developer.xlsx` | 2.649 baris, 3 kolom; 320 baris duplikat persis; 2.283 deskripsi unik; 1.295 judul unik | Eksplorasi terpisah; provenance/lisensi belum terverifikasi |
| `resource/glints_job_data_with_company.csv` | 166 baris, 10 kolom; 166 URL unik setelah query/fragment dihapus; tanpa duplikat seluruh baris | Korpus tambahan di luar eksperimen utama |
| `resource/job_list_with_description.csv` | 228 baris, 7 kolom; 228 URL unik setelah normalisasi; 22 pengulangan deskripsi | Korpus tambahan di luar eksperimen utama |
| Mendeley v3 `job_sentences.csv` | 776 baris, 4 kolom; 776 `sent_id` unik; 259 `posting_id_inferred`; teks tidak kosong dan tidak berulang persis | Sumber utama implementasi |
| Mendeley v3 `CSVFINAL2JobDataOneRow.csv` | 801 baris teks setelah header, 25 pengulangan persis, 776 teks unik | Sumber pembanding, jangan digabung lagi dengan `job_sentences.csv` |

Workbook bernama Web Developer mencampur empat portal: Glints 1.021, Jobstreet 781,
Linkedin 618, Techinasia 229. Ada judul Graphic Designer, Fashion Designer, dan Interior Designer.
Nama file tidak menjamin seluruh entri sesuai cakupan IT. Seluruh tiga tabel tambahan
tidak memiliki null menurut pembacaan pandas awal, tetapi itu tidak menjamin kelengkapan:
Jobstreet mempunyai 192 nilai gaji `Tidak ditemukan`; Glints mempunyai 13 gaji,
20 lokasi, dan 44 pengalaman `Not Specified`.
Kolom Glints `Work Type`, `Work Mode`, dan `Experience` memuat campuran teks hasil scraping.
Kolom `skills` berisi representasi literal list Python, bukan JSON; jika kelak digunakan,
baca dengan `ast.literal_eval`, validasi list string, dan jangan memakai `eval`.

## Dataset utama yang berhasil dipulihkan

Sumber: [Mendeley Data versi 3](https://data.mendeley.com/datasets/zzy8v7ggkz/3),
DOI `10.17632/zzy8v7ggkz.3`, Tri Handayani, lisensi CC BY 4.0.
Metadata API menyatakan versi 3 dipublikasikan 4 November 2026.
Angka 2025 pada judul mengacu pada periode korpus, bukan tanggal rilis versi ini.
Salinan ada di `resource/mendeley/zzy8v7ggkz-v3/` bersama `metadata.json`.
SHA-256 ketiga unduhan cocok dengan checksum penerbit.
Provenance unduhan dicatat di `references/download-manifest.json`.

`job_sentences.csv` memiliki kolom:

| Kolom | Arti dan batasan |
| --- | --- |
| `sent_id` | Identitas kalimat yang tersedia di file penerbit |
| `posting_id_inferred` | Pengelompokan lowongan hasil inferensi penerbit; bukan ID lowongan terverifikasi |
| `text` | Kalimat kebutuhan/tanggung jawab, campuran Indonesia dan Inggris |
| `flag` | Penanda kualitas penerbit; kosong berarti tidak ditandai, bukan teks hilang |

Tidak tersedia judul asli, perusahaan, URL sumber per kalimat, atau tanggal per iklan.
Codebook menyebut Loker.id, Juli–September 2025, dan 259 posting; provenance per posting
tidak dapat direkonstruksi secara independen dari file ini.

## Perbedaan data dengan dokumentasi

1. Codebook menyebut 777 kalimat; file versi 3 yang diunduh berisi **776**. Laporkan angka hasil
   pembacaan aktual dan versi file, jangan mengubah data agar cocok dengan codebook.
2. Codebook menggambarkan kolom `text` dan nama XLSX lama. Versi 3 menyediakan CSV empat kolom.
3. Codebook menyebut filter minimal enam token. Penghitungan sederhana dengan pemisahan whitespace
   menemukan **174 kalimat di bawah enam token**. Ini menunjukkan ketidaksesuaian dengan filter
   yang didokumentasikan, meski tokenizer penerbit bisa berbeda.
4. Ada **66 baris berflag**: 55 `short`, 3 `truncated`, 3 `near_duplicate`, 3 `label_prefix`,
   dan 2 `short;near_duplicate`. Jika dihitung per jenis flag: `short` 57, `near_duplicate` 5,
   `truncated` 3, `label_prefix` 3. Jangan menyamakan jumlah flag dengan jumlah baris.
5. CSV lama memuat satu teks per baris fisik, tetapi 127 baris mengandung koma tanpa quoting.
   `pandas.read_csv` dengan separator koma gagal. Jangan memakai `on_bad_lines='skip'` karena
   akan kehilangan data. Baca sebagai baris teks untuk audit; gunakan CSV empat kolom untuk pipeline.
6. Sesudah casefold dan normalisasi whitespace, 775 dari 776 teks unik kedua file cocok.
   Satu perbedaan berupa `&nbsp` yang sudah dibuang pada file kalimat.

## Eksplorasi isi dan kelayakan ekstraksi

Pilot pencocokan 21 nama teknologi beserta aliasnya menemukan istilah pada **73/776 kalimat
(9,4%)**, dengan 19 kalimat memuat lebih dari satu istilah pilot. Laravel, MySQL, React,
dan PHP masing-masing muncul pada 10 kalimat; Git dan Java pada 9;
Python, SQL dan PostgreSQL pada 6; JavaScript pada 3. Alias `Lavarel` ikut dipetakan ke Laravel.
Rincian kamus dan hitungan tersedia di [pilot-keyword-counts.json](pilot-keyword-counts.json).

Ini hitungan penyebutan berbasis kamus kecil, **bukan** hasil extractor tervalidasi atau
peringkat permintaan seluruh industri. Kamus mencakup C++, C# dan .NET, tetapi tidak
menemukan penyebutannya pada pilot ini. Alias JS tidak dicocokkan sebagai suffix `.js`
pada nama teknologi lain, tetapi alias pendek masih perlu pemeriksaan konteks.
Persentase rendah menunjukkan pentingnya mengekstraksi kompetensi umum seperti pemeliharaan,
debugging, perancangan API, dan pengelolaan database; kamus nama teknologi saja tidak cukup.
Kalimat tanpa istilah pilot tidak boleh langsung dianggap tidak relevan atau gagal ekstraksi.

## Dampak terhadap metode

- **Unit utama adalah kalimat.** Hitung satu kemunculan entitas per kalimat, satu pasangan
  co-occurrence per kalimat. Jangan menyebut frekuensi kalimat sebagai jumlah lowongan.
  Agregasi per `posting_id_inferred` hanya analisis sensitivitas dengan label ketidakpastiannya.
- **JobRole adalah prediksi heuristik.** Prioritaskan sebutan peran eksplisit, lalu aturan domain
  dominan yang terdokumentasi. Gunakan `Unknown` jika bukti tidak cukup. Jangan menentukan role
  dari skill lalu memakai role yang sama sebagai ground truth untuk menilai skill tersebut.
- **Pisahkan bukti dan pengetahuan kurasi.** Ekstraksi menyimpan `sent_id`, alias cocok,
  span teks asli, dan versi kamus pada tabel evidence. Hubungan taksonomi berasal dari kamus.
  Tidak setiap pasangan dalam kalimat membuktikan hubungan `USES_TECH` yang spesifik.
- **Inferensi domain menghasilkan kandidat.** Backend tidak otomatis mewajibkan semua framework
  Backend. Kueri kandidat harus menjelaskan jalur taksonomi dan membedakannya dari kebutuhan eksplisit.
  Cypher melakukan traversal aturan yang ditulis, bukan penalaran OWL otomatis.
- **Jaga tanda baca teknologi.** `Node.js`, `.NET`, `C++`, dan `C#` harus tetap utuh.
  Hindari kecocokan Java di dalam JavaScript. Alias pendek seperti Go, R, dan C butuh konteks.
  Salah eja seperti `Lavarel` perlu alias yang disetujui, bukan koreksi semua kata otomatis.
- **Co-occurrence bersifat simetris.** Simpan satu edge per pasangan berurutan kanonis;
  proyeksikan tidak berarah. Jangan simpan dua arah lalu menghitung dua kali.
- **Bobot bukan jarak.** `weight` adalah kekuatan/frekuensi. Untuk shortest path berbobot,
  gunakan `distance=1/weight`; PageRank dan Louvain memakai kekuatan asli.
  Degree adalah jumlah tetangga; weighted degree/strength adalah ukuran lain.
- **Tidak ada dasar tren waktu atau klaim representasi seluruh Indonesia.** Tidak tersedia
  timestamp per iklan atau desain sampling yang membuktikan representativitas nasional.

## Rencana evaluasi yang disarankan

Mulai dari 100 kalimat: 60 sampel acak tetap (`seed=42`) untuk pengembangan aturan,
40 sampel berbeda untuk evaluasi tertahan. Pilihan ukuran ini adalah rancangan awal,
bukan label yang sudah tersedia. Tambahkan set kasus sulit terpisah dari estimasi evaluasi utama:
flag, istilah bertanda baca, alias pendek, peran ambigu, dan kalimat tanpa ekstraksi.
Jika unit posting hasil inferensi digunakan, pisahkan kelompok posting antar split.

Dua anggota memberi anotasi dan menyelesaikan perbedaan. Jika kelas teknologi hanya memiliki
sedikit contoh pada holdout, tambah anotasi sebelum menyimpulkan performa per kelas;
40 kalimat bukan jaminan estimasi yang presisi. Catat label role/skill/technology,
span, dan `Unknown`; laporkan precision, recall, F1 per jenis entitas dan micro-average,
coverage, serta galat per aturan. Jangan menghitung skor sebelum gold label selesai.
Uji keutuhan graf, pemuatan dua kali tanpa perubahan jumlah/bobot, siklus taksonomi,
dan kueri inferensi dengan jawaban manual. Analisis jaringan menggunakan seed tetap
untuk Louvain; bandingkan data penuh dengan pengecualian flag kualitas yang dipilih
dan laporkan perubahan. Baris `short` tidak dibuang otomatis.

Prioritas implementasi dan batas setup ada di [desain awal](../plans/2026-11-29-initial-design.md).

## Perubahan cakupan 7 Desember 2026

Atas permintaan pengguna, korpus portal ditambahkan ke pipeline sebagai **korpus tambahan**.
Tiga berkas baru disalin tanpa diubah ke `resource/` (SHA-256 tercatat di
`reports/preprocess/summary.json`): `glints_job_data_with_company2.csv` (216 baris),
`glints_job_data_with_company3.csv` (37 baris, peran Business Analyst) dan
`job_list_with_description2.csv` (205 baris). Tiga berkas lama yang identik byte demi byte
dengan unduhan pengguna (`glints_job_data_with_company.csv`, `job_list_with_description.csv`,
`Dataset_Web Developer.xlsx`) kini juga masuk korpus.

| Keputusan | Isi |
| --- | --- |
| Unit | Kalimat untuk deskripsi (Jobstreet, workbook-Jobstreet) dan daftar tag untuk Glints/LinkedIn/Techinasia |
| Deduplikasi | URL tanpa query/fragment (Glints 104, Jobstreet 69), baris identik workbook (321), deskripsi identik ≥ 200 karakter (56) |
| Cakupan | 494 lowongan berjudul non-IT dikeluarkan (graphic/fashion/interior designer, digital marketing, data entry, admin); judul berkata kunci IT tetap masuk |
| Hasil | 9.740 entri dalam cakupan: 776 primer + 8.964 tambahan |
| Artefak scraping | Workbook-Jobstreet memecah huruf terakhir token (`PH P`, `CS S`, `SAS S`, `React J S`); dipetakan sebagai alias eksplisit |
| Pelaporan | Analisis jaringan dilaporkan untuk gabungan, primer saja, dan gabungan tanpa baris berflag |

Konsekuensi: batasan proposal 1.5.1 tidak lagi terpenuhi untuk hasil gabungan, sehingga proposal
atau laporan perlu menyebut perubahan ini. Lisensi dan izin penggunaan data portal belum
terverifikasi; korpus portal didominasi lowongan data dan web, sehingga peringkat gabungan
mencerminkan komposisi tersebut, bukan pasar kerja IT Indonesia secara representatif.

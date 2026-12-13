# Draf subbab irisan Rekayasa PL & Enterprise (Maulana)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/5-maulana.md](irisan/5-maulana.md).

## Profil kebutuhan peran irisan Rekayasa PL & Enterprise

**Software Engineer** ditetapkan pada 912 entri (5 di korpus primer): 887 dari judul, 25 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Backend, Database dan Programming Language. Skill intinya (frekuensi ≥ 15 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (186), Komunikasi (87), Kerja Sama Tim (55), Pemecahan Masalah (47) dan Pemrograman Berorientasi Objek (46). Teknologi yang paling sering disebut bersama peran ini: JavaScript (100), Java (80), SQL (65), PHP (65) dan C# (56); total 59 teknologi eksplisit dan 30 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Bootstrap, Vue.js dan CodeIgniter.

**Mobile Developer** ditetapkan pada 401 entri (10 di korpus primer): 380 dari judul, 3 dari sebutan di kalimat, dan 18 dari domain dominan. Peran ini membutuhkan domain Mobile Development dan Programming Language. Skill intinya (frekuensi ≥ 9 dan proporsi ≥ 5%) adalah Pengembangan Aplikasi Mobile (85) dan Pengembangan Perangkat Lunak (65). Teknologi yang paling sering disebut bersama peran ini: Android (67), iOS (46), Java (39), Flutter (30) dan Kotlin (29); total 22 teknologi eksplisit dan 15 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Objective-C, jQuery dan XML.

**QA Engineer** ditetapkan pada 51 entri (16 di korpus primer): 26 dari judul, 1 dari sebutan di kalimat, dan 24 dari domain dominan. Peran ini membutuhkan domain Quality Assurance. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Pengujian Perangkat Lunak (19), Penyusunan Test Case (15), Komunikasi (5), Pengujian Otomatis (4), Debugging (3), Dokumentasi Teknis (3), Pemeliharaan Aplikasi (3) dan Pengembangan Perangkat Lunak (3). Teknologi yang paling sering disebut bersama peran ini: Appium (2), Postman (1), Selenium (1), Mockito (1) dan Cucumber (1); total 7 teknologi eksplisit dan 10 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Troubleshooting, Code Review dan Clean Code.

*Catatan: peran ini hanya 51 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**ERP Developer** ditetapkan pada 171 entri (7 di korpus primer): 162 dari judul, 0 dari sebutan di kalimat, dan 9 dari domain dominan. Peran ini membutuhkan domain Backend dan Enterprise Systems. Skill intinya (frekuensi ≥ 4 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (19), Sistem ERP (18) dan Komunikasi (12). Teknologi yang paling sering disebut bersama peran ini: Odoo (17), Salesforce (16), SAP (7), ABAP (6) dan Laravel (4); total 12 teknologi eksplisit dan 41 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): jQuery, MySQL dan CodeIgniter.

**IT Consultant** ditetapkan pada 246 entri (0 di korpus primer): 246 dari judul, 0 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Business Analysis dan Enterprise Systems. Skill intinya (frekuensi ≥ 5 dan proporsi ≥ 5%) adalah Analisis Data (36), Kecerdasan Buatan (36), Komunikasi (26) dan Kerja Sama Tim (15). Teknologi yang paling sering disebut bersama peran ini: SAP (2) dan Microsoft Dynamics (1); total 2 teknologi eksplisit dan 5 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Amazon Redshift, Google Cloud Platform dan Google BigQuery.

## Aturan R4 Skill pelengkap

**Representasi.** Calon pelengkap adalah entitas yang `CO_OCCURS_WITH` (bobot ≥ 3) dengan kebutuhan kuat peran tetapi belum menjadi kebutuhan kuat itu sendiri. Skornya jumlah **NPMI** (*normalized pointwise mutual information*) terhadap **lima pemicu terkuat**, yaitu persis pemicu yang ditampilkan sebagai alasan: `NPMI = ln(lift)/ln(N/w)`, dengan `lift = w·N/(f_x·f_y)` dan N jumlah entri dalam cakupan (parameter `$total_entries`). Nilai per pemicu berada di [−1, 1].

**Alasan desain.** Dengan bobot mentah, skill generik (hub) seperti Analisis Data dan Pengembangan Perangkat Lunak menjadi pelengkap teratas di banyak peran. Jumlah lift menghilangkan hub, tetapi memihak entitas langka yang ikut di daftar tag panjang: AJAX (21 entri) menjadi pelengkap nomor satu di empat peran web karena entri yang sama terhitung ulang untuk 19 pemicu (efek AJAX). NPMI membagi ln(lift) dengan ln(N/w), sehingga pasangan dengan sedikit entri bersama tidak mendominasi. Menjumlahkan semua pemicu ganti memihak dukungan luas (Objective-C turun ke #30 untuk Mobile Developer), maka hanya lima pemicu terkuat yang dijumlahkan; angka lima sama dengan jumlah alasan yang memang ditampilkan, sehingga skor bisa diperiksa dengan tangan. Hasilnya: AJAX tidak lagi nomor satu di peran mana pun, tetapi tetap pelengkap peran web. Perbandingan delapan cara penilaian ada di `docs/review/tinjauan-aturan-inferensi.md`. Batasan yang tersisa: co-occurrence dihitung untuk seluruh korpus, bukan per peran (IT Support Specialist dan UI/UX Designer mendapat pelengkap web).

**Validasi.** 5 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 5 dari 5 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T30, T111, T112.
Pada aturan lama (bobot mentah) T111 dan T112 gagal: Analisis Data dan Pengembangan Perangkat Lunak menjadi pelengkap Backend Developer dan Data Analyst.

**Contoh penjelasan.**

- *Mengapa Matplotlib (Technology) terkait peran Data Analyst?* R4 Skill pelengkap ✓: Matplotlib berasosiasi kuat dengan kebutuhan kuat Data Analyst (R, Tableau, Power BI, Visualisasi Data, Python): jumlah NPMI 5 pemicu terkuat itu 2,3 (dari 8 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap.
  Kalimat bukti (`JST-76852754-S12`, tambahan): “strong programming skills in python, including experience with libraries such as pandas, numpy, and **matplotlib**.”
- *Mengapa Analisis Data (Skill) terkait peran Backend Developer?* R4 Skill pelengkap ✗: Analisis Data tidak masuk 10 pelengkap teratas Backend Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah.

## Validasi: verifikasi label dan analisis galat

Maulana memverifikasi 56 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 61 galat ekstraksi pada entitas domain atau peran miliknya (24 di split uji). Alias yang belum ada paling banyak (29), terutama skill umum yang ditulis dengan frasa beragam: Pengembangan Perangkat Lunak, Arsitektur Perangkat Lunak ("Software Design", "Design Patterns"), dan Optimasi Performa Aplikasi ("mengoptimalkan aplikasi"). Lima galat ditandai gold perlu dikoreksi, misalnya Pengembangan Full Stack yang disebut eksplisit tetapi tidak ada di gold. Rekap seluruh anggota ada di subbab 3.8.

## Tanggung jawab lintas: Analisis jaringan

- Graf Skill/Technology tidak berarah, gabungan: 354 simpul, 10.087 relasi, densitas 0,1614, 6 komunitas Louvain (seed 42), modularity 0,249. Stabilitas antar-seed 0–9: rata-rata kesepakatan pasangan 0,877 (minimum 0,775).
- Primer saja: 140 simpul, 345 relasi, 27 komunitas, modularity 0,546; 17 simpul terisolasi. Irisan 10 teratas dengan gabungan: degree 5, PageRank 3, betweenness 2.
- PageRank tertinggi (gabungan): JavaScript, Pengembangan Perangkat Lunak, SQL, Komunikasi dan Python. Betweenness tertinggi: Komunikasi, SQL, Python, Java dan Pengembangan Perangkat Lunak.


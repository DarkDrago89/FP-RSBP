# Tinjauan aturan R2, R3, R4 dan kueri uji (12 Des 2026)

Tahap **knowledge representation** dan **validation** pembagian v2. Semua angka di bawah dihitung
dari kamus v2 (`perubahan_kamus_irisan.py`) dan dibangkitkan ulang oleh skrip, bukan diketik manual.

## R3 Skill inti (Agil): uji sensitivitas ambang

Aturan akhir di `core_skill_threshold()`: frekuensi minimal = kuartil atas (0,75) frekuensi skill peran,
tetapi tidak kurang dari 3; proporsi minimal 5% entri peran. Kolom berikut menunjukkan jumlah skill inti
per peran bila satu parameter digeser satu langkah, sementara parameter lain tetap.

| Peran | Entri | Kuartil 0,70 | **0,75** | 0,80 | Proporsi 4% | **5%** | 6% | Minimal 2 | **3** | 5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AI/ML Engineer | 616 | 8 | 8 | 8 | 11 | 8 | 5 | 8 | 8 | 8 |
| Backend Developer | 960 | 5 | 5 | 5 | 7 | 5 | 3 | 5 | 5 | 5 |
| Business Analyst | 75 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 |
| Cloud Engineer | 17 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 |
| Data Analyst | 1812 | 6 | 6 | 6 | 7 | 6 | 6 | 6 | 6 | 6 |
| Data Annotator | 16 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Data Engineer | 1002 | 6 | 6 | 6 | 8 | 6 | 5 | 6 | 6 | 6 |
| Data Scientist | 791 | 6 | 6 | 6 | 7 | 6 | 5 | 6 | 6 | 6 |
| Database Administrator | 54 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 |
| DevOps Engineer | 56 | 13 | 13 | 7 | 13 | 13 | 7 | 13 | 13 | 6 |
| ERP Developer | 171 | 3 | 3 | 3 | 4 | 3 | 3 | 3 | 3 | 3 |
| Frontend Developer | 504 | 5 | 5 | 5 | 7 | 5 | 4 | 5 | 5 | 5 |
| Full Stack Developer | 422 | 6 | 6 | 6 | 10 | 6 | 5 | 6 | 6 | 6 |
| IT Consultant | 246 | 4 | 4 | 4 | 7 | 4 | 4 | 4 | 4 | 4 |
| IT Support Specialist | 84 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Mobile Developer | 401 | 2 | 2 | 2 | 8 | 2 | 2 | 2 | 2 | 2 |
| Network & System Administrator | 66 | 7 | 7 | 6 | 8 | 7 | 7 | 7 | 7 | 6 |
| Project Manager | 68 | 8 | 8 | 5 | 8 | 8 | 8 | 8 | 8 | 8 |
| QA Engineer | 51 | 8 | 8 | 8 | 8 | 8 | 4 | 8 | 8 | 3 |
| Security Engineer | 59 | 6 | 6 | 6 | 6 | 6 | 3 | 6 | 6 | 2 |
| Software Engineer | 912 | 5 | 5 | 5 | 9 | 5 | 3 | 5 | 5 | 5 |
| UI/UX Designer | 76 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Web Developer | 337 | 7 | 7 | 7 | 8 | 7 | 6 | 7 | 7 | 7 |
| **Total** | | **131** | **131** | **121** | **162** | **131** | **106** | **131** | **131** | **112** |

Kesimpulan: kuartil 0,70 dan 0,75 identik untuk ke-23 peran (wilayah stabil); 0,80 memotong peran
yang distribusinya datar (DevOps 13 → 7). Pada peran besar, proporsi yang menentukan. Batas minimal 5
membuang skill yang jelas inti pada peran kecil (Security Engineer tinggal 2, QA Engineer tinggal 3).

## R4 Skill pelengkap (Maulana): bobot mentah vs ternormalisasi

Skor setiap calon dihitung dari pasangan calon–pemicu (pemicu = kebutuhan kuat peran), dengan salah
satu ukuran berikut:

- bobot mentah `w`;
- cosine `w/√(f_x·f_y)`;
- lift `w·N/(f_x·f_y)`;
- NPMI `ln(lift)/ln(N/w)`.

N = 9710 entri dalam cakupan. Tiga ukuran pertama dijumlahkan atas semua pemicu. Yang dipakai sekarang
adalah **NPMI yang dijumlahkan atas lima pemicu terkuat**. Syarat bobot minimal 3 dan pengecualian
kebutuhan kuat tidak berubah. Lima calon teratas per ukuran:

| Peran | Mentah | Cosine | Lift | NPMI 5 pemicu terkuat (dipakai) |
|---|---|---|---|---|
| Backend Developer | React, Pengembangan Frontend, Analisis Data, jQuery, Angular | React, jQuery, Pengembangan Frontend, MongoDB, Angular | AJAX, MongoDB, Hibernate, RabbitMQ, JSON | jQuery, MongoDB, Hibernate, Bootstrap, CodeIgniter |
| Data Analyst | Pengembangan Perangkat Lunak, JavaScript, Java, Machine Learning, MySQL | Perancangan Basis Data, Rekayasa Data, Pengembangan Perangkat Lunak, Machine Learning, Pemrosesan Big Data | Matplotlib, Google Sheets, Google Workspace, SAS, Metabase | Matplotlib, Google Sheets, Metabase, SAS, Looker |
| Frontend Developer | SQL, Python, Laravel, Manajemen Basis Data, PostgreSQL | Laravel, SQL, Spring Boot, JSON, Python | AJAX, Firebase, Webpack, CodeIgniter, XML | Laravel, AJAX, Firebase, CodeIgniter, Pengembangan Full Stack |
| QA Engineer | Kerja Sama Tim, Pemecahan Masalah, Pengembangan Backend, JavaScript, Java | Pengembangan Backend, Troubleshooting, Pemecahan Masalah, Manajemen Basis Data, Kerja Sama Tim | Praktik DevOps, Jest, Troubleshooting, Postman, Code Review | Troubleshooting, Code Review, Clean Code, Deployment Aplikasi, Unit Testing |
| Mobile Developer | PHP, SQL, Pengembangan Frontend, Pemecahan Masalah, MySQL | PHP, Pengembangan Frontend, MySQL, jQuery, Node.js | Objective-C, XML, Dart, AJAX, jQuery | Objective-C, jQuery, XML, Bootstrap, Sass |
| DevOps Engineer | Analisis Data, JavaScript, Berpikir Analitis, Java, Pengembangan Backend | Kubernetes, Microsoft Azure, Berpikir Analitis, Java, MySQL | Kubernetes, Virtualisasi, GitLab, Microsoft Azure, Penyusunan Test Case | Kubernetes, Microsoft Azure, Komputasi Awan, RabbitMQ, MongoDB |
| Business Analyst | Python, Pengembangan Perangkat Lunak, Berpikir Analitis, Pemecahan Masalah, Statistika | Berpikir Analitis, Python, Pemecahan Masalah, Pengembangan Perangkat Lunak, Statistika | Jira, Odoo, Jenkins, Arsitektur Perangkat Lunak, Confluence | Arsitektur Perangkat Lunak, Statistika, Microsoft Excel, Python, Clean Code |
| Security Engineer | SQL, Python, Komunikasi, Pengembangan Perangkat Lunak, Statistika | Machine Learning, SQL, Pengembangan Perangkat Lunak, Python, Statistika | Firewall, Arsitektur Microservices, Unit Testing, Jenkins, Optimasi Performa Aplikasi | Arsitektur Microservices, Optimasi Performa Aplikasi, Pengujian Perangkat Lunak, Unit Testing, Google Cloud Platform |

Perbandingan ukuran:

- **Bobot mentah** didominasi skill generik: Analisis Data pada Backend dan DevOps, Pengembangan
  Perangkat Lunak pada Data Analyst.
- **Cosine** mengurangi hub tetapi belum menghilangkannya.
- **Lift** menghilangkan hub, tetapi menimbulkan **efek AJAX** (lihat di bawah).

Ukuran yang dipakai ada di `cypher/10-inferensi.cypher`, di cermin Python (`rsbp.inference.npmi`,
`TOP_TRIGGERS = 5`), dan di `cypher/50-penjelasan.cypher`. Parameternya tetap `$total_entries` = N.

### Efek AJAX dan perbaikannya (12 Des 2026)

Dengan jumlah lift, AJAX menjadi pelengkap nomor satu untuk Backend, Frontend, Full Stack, dan Web
Developer. AJAX juga masuk lima besar di 8 dari 23 peran, termasuk IT Support Specialist dan Mobile
Developer. Ada dua penyebab yang saling memperkuat:

1. **Lift memihak entitas langka.** Lift sebanding dengan `1/f_y`. AJAX hanya muncul di 21 entri,
   sehingga tiga entri bersama C# sudah memberi lift 10,4. MongoDB (67 entri) butuh 10 entri bersama
   untuk mencapai lift yang sama.
2. **Pemicu yang berulang ikut dijumlahkan.** Sebagian besar dari 21 entri AJAX adalah daftar tag
   panjang (`... php, mysql, ajax, javascript, jquery, html, css ...`). Entri yang sama terhitung lagi
   untuk setiap pemicu yang ada di daftar itu: 19 dari 37 pemicu Backend Developer. Total bobotnya 151
   padahal entrinya hanya 21, rata-rata 7 pemicu per entri.

Pilihan yang dibandingkan pada ke-23 peran. "Hub" di sini berarti skill atau teknologi dengan frekuensi
≥ 400: Analisis Data, JavaScript, Kerja Sama Tim, Komunikasi, Pengembangan Perangkat Lunak, Python, SQL.

| Skor calon | Hub di 5 besar (dari 115) | AJAX di 5 besar (peran) | Catatan |
|---|---:|---:|---|
| Jumlah lift (sebelumnya) | 1 | 8 | AJAX nomor satu di 4 peran web |
| Rata-rata lift | 0 | 1 | Entitas sangat langka naik (Amazon EMR, Azure Synapse ke Backend Developer) |
| Jumlah leverage `w − f_x·f_y/N` | 24 | 0 | Hub kembali |
| Jumlah `w · ln(lift)` (kontribusi informasi bersama) | 18 | 0 | Hub kembali |
| Jumlah lift dengan *smoothing* `f_y + 50` | 3 | 0 | Konstanta 50 harus disetel |
| Jumlah NPMI, semua pemicu | 3 | 1 | Memihak dukungan luas: Objective-C turun ke #30 (Mobile), Hibernate ke #21 (Backend); JSON dan XML naik ke puncak peran web |
| Jumlah NPMI, 3 pemicu terkuat | 2 | 2 | Mirip 5 pemicu, tetapi alasan yang ditampilkan jadi lebih sedikit dari biasanya |
| **Jumlah NPMI, 5 pemicu terkuat** | 3 | 4 | AJAX tidak lagi nomor satu di peran mana pun; Objective-C #1 (Mobile), Hibernate #3 (Backend) |

Alasan memilih NPMI lima pemicu terkuat:

- **NPMI mengoreksi kelangkaan.** NPMI (*normalized pointwise mutual information*, Bouma 2009) adalah
  ukuran baku untuk mengoreksi bias PMI dan lift terhadap kejadian langka. Pembagi `ln(N/w)` membesar
  ketika pasangan hanya punya sedikit entri bersama. Nilainya terbatas di [−1, 1]: 1 berarti selalu
  bersama, 0 berarti independen.
- **Lima pemicu menahan efek dukungan luas.** Daftar tag panjang yang berulang tidak lagi terhitung
  untuk belasan pemicu. Entitas khas peran yang hanya didukung sedikit pemicu tetap bisa bersaing.
- **Skor sama dengan alasan yang ditampilkan.** Kolom `karena` memang sudah menampilkan lima pemicu
  sejak awal. Kini skornya persis jumlah NPMI kelima pemicu itu, jadi `rsbp explain` dan kueri
  penjelasan bisa diperiksa ulang dengan tangan. Angka 5 bukan hasil penyetelan baru.
- **AJAX tetap ada di peran web, di peringkat yang wajar.** Peringkatnya: Frontend #2, Web Developer
  #3, Full Stack #4, Software Engineer #4, Backend #8. AJAX memang relevan untuk pengembangan web, jadi
  ia tidak dihapus. IT Support Specialist (#8) dan Mobile Developer (#10) masih menyebutnya, tetapi di
  luar lima besar.

Pemeriksaan:

- Uji unit `test_complementary_does_not_favour_rare_tag_list_entity` memodelkan efek AJAX. Entitas
  5 entri yang selalu ikut daftar tag menang dengan jumlah lift, tetapi kalah dari MongoDB dengan NPMI.
- Uji `test_complementary_sums_only_strongest_triggers` memastikan skor = jumlah NPMI pemicu di kolom
  `karena`.
- Neo4j dan cermin Python identik untuk 1150 baris pelengkap ke-23 peran: skor, urutan, alasan, dan
  jumlah pemicu.

**Batasan yang tersisa (dicatat, tidak disetel lagi):**

- **Co-occurrence tetap global.** IT Support Specialist masih mendapat pelengkap web (JavaScript,
  jQuery, PHP), dan UI/UX Designer mendapat JavaScript, HTML, dan CSS (Canva di #6). Penyebabnya bobot
  co-occurrence dihitung dari seluruh korpus, bukan per peran. Ini batasan desain R4, bukan masalah
  normalisasi.
- **Peran kecil tetap rapuh.** Database Administrator (54 entri) mendapat Redis dan Jenkins dari
  sedikit lowongan.

## R2 Teknologi implisit (Hisyam): status eksplisit vs kandidat

Kueri uji mendapat dua jenis harapan baru: `eksplisit` dan `kandidat`. Entitas harus muncul **dengan**
status tersebut, sehingga kandidat dari taksonomi tidak pernah lolos sebagai kebutuhan pasti (T40–T43).
Di seluruh 23 peran ada 437 pasangan eksplisit dan 443 kandidat. Kandidat tidak dibatasi jumlahnya di
aturan, karena aturannya memang menghasilkan *ruang* teknologi domain; batasnya ada di pelaporan:
`rsbp explain` dan laporan hanya menyebut kandidat sebagai kandidat, tidak pernah sebagai kebutuhan.

## R1 Pewarisan domain (Andie)

Diuji untuk teknologi multi-induk (Kotlin, Firebase, Splunk mewarisi semua leluhurnya) dan kasus negatif
(Docker tidak mewarisi Cloud Computing; Figma tidak mewarisi Software Development): T33–T39.

## Kueri uji: sebelum dan sesudah

Jawaban 81 kueri uji baru (T33–T113, minimal 2 positif dan 1 negatif per peran untuk ke-23 peran)
ditulis **sebelum** kamus dan aturan diubah, dari nama baku kamus dan pengetahuan domain.

| Kondisi | Lolos |
|---|---:|
| Kamus v1 + aturan lama (baseline) | 111/113 |
| Kamus v2 + R3 final + R4 lift (cermin Python) | 113/113 |
| Kamus v2 + R3 final + R4 NPMI 5 pemicu (cermin Python) | 113/113 |
| R4 NPMI 5 pemicu, dijalankan di Neo4j (`rsbp infer`) | 113/113, 0 beda dengan cermin Python |

Yang gagal di baseline: T111, T112, keduanya uji negatif R4 (skill hub sebagai pelengkap).
Tidak ada uji yang berubah dari lolos menjadi gagal.

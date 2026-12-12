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

Skor setiap calon = jumlah, terhadap semua kebutuhan kuat peran (pemicu), dari: bobot mentah `w`;
cosine `w/√(f_x·f_y)`; atau lift `w·N/(f_x·f_y)` dengan N = 9710 entri dalam cakupan. Syarat bobot
minimal 3 dan pengecualian kebutuhan kuat tetap sama. Lima calon teratas:

| Peran | Mentah | Cosine | Lift (dipakai) |
|---|---|---|---|
| Backend Developer | React, Pengembangan Frontend, Analisis Data, jQuery, Angular | React, jQuery, Pengembangan Frontend, MongoDB, Angular | AJAX, MongoDB, Hibernate, RabbitMQ, JSON |
| Data Analyst | Pengembangan Perangkat Lunak, JavaScript, Java, Machine Learning, MySQL | Perancangan Basis Data, Rekayasa Data, Pengembangan Perangkat Lunak, Machine Learning, Pemrosesan Big Data | Matplotlib, Google Sheets, Google Workspace, SAS, Metabase |
| Frontend Developer | SQL, Python, Laravel, Manajemen Basis Data, PostgreSQL | Laravel, SQL, Spring Boot, JSON, Python | AJAX, Firebase, Webpack, CodeIgniter, XML |
| QA Engineer | Kerja Sama Tim, Pemecahan Masalah, Pengembangan Backend, JavaScript, Java | Pengembangan Backend, Troubleshooting, Pemecahan Masalah, Manajemen Basis Data, Kerja Sama Tim | Praktik DevOps, Jest, Troubleshooting, Postman, Code Review |
| Mobile Developer | PHP, SQL, Pengembangan Frontend, Pemecahan Masalah, MySQL | PHP, Pengembangan Frontend, MySQL, jQuery, Node.js | Objective-C, XML, Dart, AJAX, jQuery |
| DevOps Engineer | Analisis Data, JavaScript, Berpikir Analitis, Java, Pengembangan Backend | Kubernetes, Microsoft Azure, Berpikir Analitis, Java, MySQL | Kubernetes, Virtualisasi, GitLab, Microsoft Azure, Penyusunan Test Case |
| Business Analyst | Python, Pengembangan Perangkat Lunak, Berpikir Analitis, Pemecahan Masalah, Statistika | Berpikir Analitis, Python, Pemecahan Masalah, Pengembangan Perangkat Lunak, Statistika | Jira, Odoo, Jenkins, Arsitektur Perangkat Lunak, Confluence |
| Security Engineer | SQL, Python, Komunikasi, Pengembangan Perangkat Lunak, Statistika | Machine Learning, SQL, Pengembangan Perangkat Lunak, Python, Statistika | Firewall, Arsitektur Microservices, Unit Testing, Jenkins, Optimasi Performa Aplikasi |

Bobot mentah didominasi skill generik (Analisis Data pada Backend/DevOps, Pengembangan Perangkat Lunak
pada Data Analyst). Cosine mengurangi hub tetapi belum menghilangkannya. Lift memberi rekomendasi yang
spesifik terhadap peran. Lift cenderung mengangkat entitas langka; syarat bobot minimal 3 (tiga entri
bersama) menahan pasangan kebetulan. Lift dipakai di `cypher/10-inferensi.cypher`, cermin Python, dan
`cypher/50-penjelasan.cypher`; parameter baru `$total_entries` = N.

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
| Sama, dijalankan di Neo4j (`rsbp infer`) | 113/113, 0 beda dengan cermin Python |

Yang gagal di baseline: T111, T112, keduanya uji negatif R4 (skill hub sebagai pelengkap).
Tidak ada uji yang berubah dari lolos menjadi gagal.

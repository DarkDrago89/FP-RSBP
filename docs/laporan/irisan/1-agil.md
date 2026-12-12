# Irisan Data & Bisnis (Agil): inferencing dan explanation

Peran: Data Analyst, Business Analyst, Project Manager, Data Annotator. Domain milik: Data Analytics, Business Analysis, Project Management, Professional Skills, Office Tool. Aturan milik: R3 Skill inti.
Dibangkitkan oleh `scripts/kerja_irisan.py` dari kamus beku v2 (impor Neo4j `75bd87253a232b1d`).
Aturan dihitung dengan cermin Python yang identik dengan Neo4j (`rsbp infer`: 113/113, 0 beda).

## 1. Semua aturan untuk peran irisan

| Peran | Entri | Skill inti (frekuensi) | Teknologi eksplisit teratas (bukti) | Eksplisit / kandidat | Pelengkap teratas (NPMI) |
|---|---:|---|---|:---:|---|
| Data Analyst | 1812 | Analisis Data (444), Statistika (191), Komunikasi (148), Pelaporan Data (143), Visualisasi Data (127), Kerja Sama Tim (125) | Microsoft Excel (150), SQL (142), Power BI (88), Tableau (76), Looker Studio (22) | 23 / 13 | Matplotlib (2,3), Google Sheets (2,3), Metabase (2,2), SAS (2,1), Looker (2,1) |
| Business Analyst | 75 | Analisis Bisnis (20), Analisis Kebutuhan (19), Komunikasi (11), Analisis Proses Bisnis (10), Kerja Sama Tim (8), Manajemen Proyek (7), Metodologi Agile (7), Analisis Data (6), Bahasa Inggris (6), Pemodelan Sistem (6), Sistem ERP (6) | Jira (4) | 1 / 8 | Arsitektur Perangkat Lunak (1,3), Statistika (1,3), Microsoft Excel (1,2), Python (1,2), Clean Code (1,1) |
| Project Manager | 68 | Manajemen Proyek (14), Metodologi Agile (14), Komunikasi (11), Kecerdasan Buatan (7), Pengembangan Perangkat Lunak (7), Kepemimpinan (5), Kerja Sama Tim (5), Pemecahan Masalah (5) | Jira (1), Confluence (1) | 2 / 7 | CSS (1,7), HTML (1,7), MySQL (1,5), JSON (1,5), jQuery (1,5) |
| Data Annotator | 16 | Anotasi Data (6), Kecerdasan Buatan (6) |  | 0 / 25 | Machine Learning (0,4), Hugging Face (0,4), Generative AI (0,4), Computer Vision (0,4), OpenAI API (0,4) |

## 2. Aturan milik irisan untuk semua peran: R3 Skill inti

| Peran | Entri | Ambang (frekuensi; proporsi) | Skill inti |
|---|---:|---|---|
| AI/ML Engineer | 616 | ≥ 12; ≥ 5% | Kecerdasan Buatan (230), Machine Learning (116), Kerja Sama Tim (52), Computer Vision (50), Deployment Aplikasi (42), Generative AI (34), Komunikasi (33), Analisis Data (31) |
| Backend Developer | 960 | ≥ 26; ≥ 5% | Pengembangan Perangkat Lunak (160), Pengembangan Backend (154), Komunikasi (59), Pemrograman Berorientasi Objek (55), Manajemen Basis Data (50) |
| Business Analyst | 75 | ≥ 6; ≥ 5% | Analisis Bisnis (20), Analisis Kebutuhan (19), Komunikasi (11), Analisis Proses Bisnis (10), Kerja Sama Tim (8), Manajemen Proyek (7), Metodologi Agile (7), Analisis Data (6), Bahasa Inggris (6), Pemodelan Sistem (6), Sistem ERP (6) |
| Cloud Engineer | 17 | ≥ 3; ≥ 5% | Komunikasi (6), Komputasi Awan (5), Bahasa Inggris (3) |
| Data Analyst | 1812 | ≥ 21; ≥ 5% | Analisis Data (444), Statistika (191), Komunikasi (148), Pelaporan Data (143), Visualisasi Data (127), Kerja Sama Tim (125) |
| Data Annotator | 16 | ≥ 6; ≥ 5% | Anotasi Data (6), Kecerdasan Buatan (6) |
| Data Engineer | 1002 | ≥ 20; ≥ 5% | ETL & Pipeline Data (163), Analisis Data (93), Rekayasa Data (81), Data Warehousing (72), Kerja Sama Tim (68), Perancangan Basis Data (60) |
| Data Scientist | 791 | ≥ 14; ≥ 5% | Analisis Data (116), Sains Data (86), Statistika (74), Machine Learning (69), Komunikasi (49), Kecerdasan Buatan (41) |
| Database Administrator | 54 | ≥ 3; ≥ 5% | Manajemen Basis Data (26), Perancangan Basis Data (5), Basis Data NoSQL (4) |
| DevOps Engineer | 56 | ≥ 3; ≥ 5% | Monitoring Sistem (10), CI/CD (9), Deployment Aplikasi (9), Pengembangan Perangkat Lunak (9), Praktik DevOps (8), Komunikasi (7), Troubleshooting (4), Containerization (3), Dokumentasi Teknis (3), Keamanan Informasi (3), Kerja Sama Tim (3), Pemecahan Masalah (3), Pengujian Otomatis (3) |
| ERP Developer | 171 | ≥ 4; ≥ 5% | Pengembangan Perangkat Lunak (19), Sistem ERP (18), Komunikasi (12) |
| Frontend Developer | 504 | ≥ 9; ≥ 5% | Pengembangan Frontend (95), Perancangan UI/UX (41), Pemrograman Web (36), Pengembangan Perangkat Lunak (36), Desain Responsif (26) |
| Full Stack Developer | 422 | ≥ 9; ≥ 5% | Pengembangan Perangkat Lunak (71), Pengembangan Frontend (62), Pengembangan Backend (58), Komunikasi (40), Pengembangan Full Stack (40), Pemrograman Web (25) |
| IT Consultant | 246 | ≥ 5; ≥ 5% | Analisis Data (36), Kecerdasan Buatan (36), Komunikasi (26), Kerja Sama Tim (15) |
| IT Support Specialist | 84 | ≥ 3; ≥ 5% | Instalasi Perangkat (47), Troubleshooting (23), Dukungan Teknis (21), Pemeliharaan Aplikasi (10) |
| Mobile Developer | 401 | ≥ 9; ≥ 5% | Pengembangan Aplikasi Mobile (85), Pengembangan Perangkat Lunak (65) |
| Network & System Administrator | 66 | ≥ 3; ≥ 5% | Administrasi Jaringan (22), Administrasi Server (12), Troubleshooting (10), Komunikasi (8), Pemeliharaan Aplikasi (6), Keamanan Informasi (5), Internet of Things (4) |
| Project Manager | 68 | ≥ 5; ≥ 5% | Manajemen Proyek (14), Metodologi Agile (14), Komunikasi (11), Kecerdasan Buatan (7), Pengembangan Perangkat Lunak (7), Kepemimpinan (5), Kerja Sama Tim (5), Pemecahan Masalah (5) |
| QA Engineer | 51 | ≥ 3; ≥ 5% | Pengujian Perangkat Lunak (19), Penyusunan Test Case (15), Komunikasi (5), Pengujian Otomatis (4), Debugging (3), Dokumentasi Teknis (3), Pemeliharaan Aplikasi (3), Pengembangan Perangkat Lunak (3) |
| Security Engineer | 59 | ≥ 3; ≥ 5% | Keamanan Informasi (24), Analisis Data (10), Deployment Aplikasi (4), Code Review (3), Kecerdasan Buatan (3), Manajemen Basis Data (3) |
| Software Engineer | 912 | ≥ 15; ≥ 5% | Pengembangan Perangkat Lunak (186), Komunikasi (87), Kerja Sama Tim (55), Pemecahan Masalah (47), Pemrograman Berorientasi Objek (46) |
| UI/UX Designer | 76 | ≥ 3; ≥ 5% | Perancangan UI/UX (37), Kerja Sama Tim (7), Komunikasi (6) |
| Web Developer | 337 | ≥ 8; ≥ 5% | Pemrograman Web (62), Pengembangan Perangkat Lunak (32), Pengembangan Frontend (24), Perancangan UI/UX (23), Komunikasi (22), Kerja Sama Tim (21), Pengembangan Backend (19) |

## 3. Kesimpulan yang ditandai janggal

Pemeriksaan otomatis: peran kecil (< 60 entri), skill inti didominasi soft skill, pelengkap
berupa hub (degree centrality > 0,5), pelengkap dari satu pemicu, dan kandidat > 3× eksplisit.

- **Business Analyst**: Pelengkap lima besar yang berupa hub (degree centrality > 0,5): Python.
- **Business Analyst**: Kandidat (8) jauh melebihi teknologi eksplisit (1); domain peran lebar dibanding buktinya.
- **Project Manager**: Pelengkap lima besar yang berupa hub (degree centrality > 0,5): CSS, HTML, MySQL.
- **Project Manager**: Kandidat (7) jauh melebihi teknologi eksplisit (2); domain peran lebar dibanding buktinya.
- **Data Annotator**: Hanya 16 entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.
- **Data Annotator**: Pelengkap lima besar dari satu pemicu saja (asosiasi kuat tetapi dukungan sempit): Machine Learning, Hugging Face, Generative AI, Computer Vision, OpenAI API.
- **Data Annotator**: Kandidat (25) jauh melebihi teknologi eksplisit (0); domain peran lebar dibanding buktinya.

Tinjauan manual:

- Data Analyst: pelengkap NPMI (Matplotlib, Google Sheets, Metabase, SAS, Looker) sesuai peran; dengan bobot mentah pelengkap teratasnya Pengembangan Perangkat Lunak, JavaScript, dan Java.
- Project Manager: Kecerdasan Buatan masuk skill inti (7 dari 68 entri) karena beberapa lowongan PM untuk proyek AI. Ini ciri korpus, bukan kebutuhan umum PM.
- Business Analyst: Sistem ERP masuk skill inti (6 entri) dari BA di proyek implementasi ERP; wajar untuk korpus ini.
- Data Annotator: 16 entri dan nol teknologi eksplisit; semua pelengkapnya dari satu pemicu. Kesimpulan peran ini tidak stabil dan sebaiknya dilaporkan sebagai indikasi saja.
- Justifikasi lemah: kalimat "annotation drives ai's capabilities" adalah deskripsi perusahaan, bukan syarat kerja.

## 4. Penjelasan per peran

Untuk setiap peran: ringkasan (R5 penetapan peran) dan penjelasan beberapa entitas dengan aturan
berbeda, termasuk kesimpulan negatif (mengapa *bukan*). Kalimat split test tidak ditampilkan.

### Data Analyst

`rsbp explain --role "Data Analyst" --teks` · 1812 entri ditetapkan ke Data Analyst: 1704 dari judul lowongan, 106 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Microsoft Excel** (`rsbp explain --role "Data Analyst" --entity "Microsoft Excel" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Microsoft Excel diwarisi ke domain lewat rantai ISA: Microsoft Excel → Spreadsheet Tool → Data Analytics → Data & AI |
| R2 Teknologi implisit | ✓ | Microsoft Excel berada di bawah domain Data Analytics yang dibutuhkan Data Analyst (Microsoft Excel → Spreadsheet Tool → Data Analytics) DAN disebut bersama peran ini di 150 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Microsoft Excel sudah menjadi kebutuhan kuat Data Analyst (frekuensi 150), jadi bukan pelengkap. |

- `MEN-S0242` (mendeley, primer): “Menangani dokumentasi pelaporan menggunakan **Ms Excel**”
- `GLI-003c6998-T` (glints, tambahan): “['Power BI', 'Statistical Data Analysis', 'Data Analytics', 'Government Relations', '**Microsoft Excel**', 'SQL']”

**R3 skill inti: Analisis Data** (`rsbp explain --role "Data Analyst" --entity "Analisis Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Analisis Data adalah bagian (PART_OF) dari domain Data Analytics; rantainya: Analisis Data → Data Analytics → Data & AI |
| R3 Skill inti | ✓ | Analisis Data muncul di 444 dari 1812 entri Data Analyst (24,5%), memenuhi ambang frekuensi ≥ 21 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Analisis Data sudah menjadi kebutuhan kuat Data Analyst (frekuensi 444), jadi bukan pelengkap. |

- `MEN-S0288` (mendeley, primer): “**Menganalisis data** pasar untuk mengidentifikasi peluang baru”
- `MEN-S0320` (mendeley, primer): “mengidentifikasi berbagai alat seperti crash reporting dan **analytics**”

**R4 pelengkap: Matplotlib** (`rsbp explain --role "Data Analyst" --entity "Matplotlib" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Matplotlib diwarisi ke domain lewat rantai ISA: Matplotlib → ML Library → Machine Learning & AI → Data & AI |
| R2 Teknologi implisit | ✗ | Matplotlib tidak berada di bawah domain yang dibutuhkan Data Analyst (Data Analytics, Database), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | Matplotlib berasosiasi kuat dengan kebutuhan kuat Data Analyst (R, Tableau, Power BI, Visualisasi Data, Python): jumlah NPMI 5 pemicu terkuat itu 2,3 (dari 8 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `JST-76852754-S12` (jobstreet, tambahan): “strong programming skills in python, including experience with libraries such as pandas, numpy, and **matplotlib**.”
- `JST-82285910-S03` (jobstreet, tambahan): “responsibilities: - collect, clean, and preprocess iot battery data generated by electric vehicles using various tools and programming languages (e.g., python, sql) - analyze battery performance metrics, including charge/discharge cycles, temperature, voltage, and current, to identify patterns, trends, and anomalies - develop and implement statistical models and algorithms to predict battery degra”

**Negatif: mengapa bukan skill inti: Berpikir Analitis** (`rsbp explain --role "Data Analyst" --entity "Berpikir Analitis" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Berpikir Analitis adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Berpikir Analitis → Professional Skills |
| R3 Skill inti | ✗ | Berpikir Analitis bukan skill inti Data Analyst: proporsi 4,9% < 5,0%. |
| R4 Skill pelengkap | ✗ | Berpikir Analitis sudah menjadi kebutuhan kuat Data Analyst (frekuensi 89), jadi bukan pelengkap. |

- `GLI-19532146-T` (glints, tambahan): “['Presentation Skills', '**Analytical Skills**', 'Statistical Data Analysis']”
- `GLI-1aa98ff3-T` (glints, tambahan): “['Microsoft Office', 'Teamwork', 'Microsoft Excel', '**Analytical Skills**']”

**Negatif: kandidat, bukan kebutuhan pasti: Redis** (`rsbp explain --role "Data Analyst" --entity "Redis" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Redis diwarisi ke domain lewat rantai ISA: Redis → NoSQL Database → Database → Data & AI |
| R2 Teknologi implisit | ✓ | Redis hanya disimpulkan dari taksonomi (Redis → NoSQL Database → Database): domainnya dibutuhkan Data Analyst, tetapi Redis tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Redis tidak masuk 10 pelengkap teratas Data Analyst: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Redis pada entri Data Analyst; justifikasinya rantai dan angka.

### Business Analyst

`rsbp explain --role "Business Analyst" --teks` · 75 entri ditetapkan ke Business Analyst: 54 dari judul lowongan, 19 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Jira** (`rsbp explain --role "Business Analyst" --entity "Jira" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Jira diwarisi ke domain lewat rantai ISA: Jira → Project Management Tool → Project Management → Business & Management |
| R2 Teknologi implisit | ✓ | Jira berada di bawah domain Project Management yang dibutuhkan Business Analyst (Jira → Project Management Tool → Project Management) DAN disebut bersama peran ini di 4 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Jira tidak masuk 10 pelengkap teratas Business Analyst: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `GLI-902a63db-T` (glints, tambahan): “['Software Documentation', 'Business Process Improvement', 'Agile Methodologies', 'Presentation Skills', '**Jira**', 'Business Analysis', 'SDLC', 'Scrum']”
- `GLI-a8202bbe-T` (glints, tambahan): “['Agile Methodologies', 'SDLC', 'Software Documentation', 'Business Analysis', '**Jira**', 'English Language', 'Team Leadership', 'Business Process Improvement', 'Scrum']”

**R3 skill inti: Analisis Bisnis** (`rsbp explain --role "Business Analyst" --entity "Analisis Bisnis" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Analisis Bisnis adalah bagian (PART_OF) dari domain Business Analysis; rantainya: Analisis Bisnis → Business Analysis → Business & Management |
| R3 Skill inti | ✓ | Analisis Bisnis muncul di 20 dari 75 entri Business Analyst (26,7%), memenuhi ambang frekuensi ≥ 6 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Analisis Bisnis sudah menjadi kebutuhan kuat Business Analyst (frekuensi 20), jadi bukan pelengkap. |

- `GLI-05d11f56-T` (glints, tambahan): “['Business Management', 'Business Process Improvement', 'CRM', '**Business Analysis**', 'ERP Software']”
- `GLI-35be9d94-T` (glints, tambahan): “['**Business Analysis**', 'IT Project Management', 'Multifinance']”

**R4 pelengkap: Arsitektur Perangkat Lunak** (`rsbp explain --role "Business Analyst" --entity "Arsitektur Perangkat Lunak" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Arsitektur Perangkat Lunak adalah bagian (PART_OF) dari domain Software Development; rantainya: Arsitektur Perangkat Lunak → Software Development |
| R3 Skill inti | ✗ | Arsitektur Perangkat Lunak bukan skill inti Business Analyst: frekuensi 1 < 6 dan proporsi 1,3% < 5,0%. |
| R4 Skill pelengkap | ✓ | Arsitektur Perangkat Lunak berasosiasi kuat dengan kebutuhan kuat Business Analyst (Analisis Kebutuhan, Pemodelan Sistem, Metodologi Agile, Komunikasi, SQL): jumlah NPMI 5 pemicu terkuat itu 1,3 (dari 5 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `MEN-S0631` (mendeley, primer): “Menganalisis kebutuhan pengguna, merancang **arsitektur sistem**, dan mengimplementasikan solusi teknologi yang andal dan efisien”

**Negatif: mengapa bukan skill inti: Presentasi** (`rsbp explain --role "Business Analyst" --entity "Presentasi" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Presentasi adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Presentasi → Professional Skills |
| R3 Skill inti | ✗ | Presentasi bukan skill inti Business Analyst: frekuensi 5 < 6. |
| R4 Skill pelengkap | ✗ | Presentasi tidak masuk 10 pelengkap teratas Business Analyst: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `GLI-24a0d474-T` (glints, tambahan): “['GIT', 'Teamwork', 'SQL', 'Business Process Improvement', '**Presentation Skills**', 'Agile Methodologies', 'Brd', 'FSD', 'Figma']”
- `GLI-24f20bd1-T` (glints, tambahan): “['BRD', 'FlowChart', '**Presentation Skills**', 'Analytical Skills']”

**Negatif: kandidat, bukan kebutuhan pasti: Confluence** (`rsbp explain --role "Business Analyst" --entity "Confluence" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Confluence diwarisi ke domain lewat rantai ISA: Confluence → Project Management Tool → Project Management → Business & Management |
| R2 Teknologi implisit | ✓ | Confluence hanya disimpulkan dari taksonomi (Confluence → Project Management Tool → Project Management): domainnya dibutuhkan Business Analyst, tetapi Confluence tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Confluence tidak masuk 10 pelengkap teratas Business Analyst: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Confluence pada entri Business Analyst; justifikasinya rantai dan angka.

### Project Manager

`rsbp explain --role "Project Manager" --teks` · 68 entri ditetapkan ke Project Manager: 53 dari judul lowongan, 12 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Jira** (`rsbp explain --role "Project Manager" --entity "Jira" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Jira diwarisi ke domain lewat rantai ISA: Jira → Project Management Tool → Project Management → Business & Management |
| R2 Teknologi implisit | ✓ | Jira berada di bawah domain Project Management yang dibutuhkan Project Manager (Jira → Project Management Tool → Project Management) DAN disebut bersama peran ini di 1 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Jira tidak masuk 10 pelengkap teratas Project Manager: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `JST-82090034-S14` (jobstreet, tambahan): “proficient in project management tools, such as **jira** and figma.”

**R3 skill inti: Manajemen Proyek** (`rsbp explain --role "Project Manager" --entity "Manajemen Proyek" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Manajemen Proyek adalah bagian (PART_OF) dari domain Project Management; rantainya: Manajemen Proyek → Project Management → Business & Management |
| R3 Skill inti | ✓ | Manajemen Proyek muncul di 14 dari 68 entri Project Manager (20,6%), memenuhi ambang frekuensi ≥ 5 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Manajemen Proyek sudah menjadi kebutuhan kuat Project Manager (frekuensi 14), jadi bukan pelengkap. |

- `MEN-S0257` (mendeley, primer): “Mendukung **manajemen proyek** IT dalam dokumentasi”
- `MEN-S0666` (mendeley, primer): “Melaporkan progres pekerjaan kepada atasan sesuai **timeline proyek**”

**R4 pelengkap: CSS** (`rsbp explain --role "Project Manager" --entity "CSS" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | CSS diwarisi ke domain lewat rantai ISA: CSS → Web Markup & Styling → Frontend → Software Development |
| R2 Teknologi implisit | ✗ | CSS tidak berada di bawah domain yang dibutuhkan Project Manager (Business Analysis, Project Management), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | CSS berasosiasi kuat dengan kebutuhan kuat Project Manager (JavaScript, PHP, Metodologi Agile, Pengembangan Perangkat Lunak, Manajemen Proyek): jumlah NPMI 5 pemicu terkuat itu 1,7 (dari 8 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0876-T` (webdev_techinasia, tambahan): “mysql javascript php html **css** java python business developer product management communication skills sale market project”
- `WEB-0943-T` (webdev_techinasia, tambahan): “project management business developer partnership php javascript marketing communication java skills mysql sale market digital analysis html **css** strategy adobe photoshop product content python”

**Negatif: mengapa bukan skill inti: Bahasa Inggris** (`rsbp explain --role "Project Manager" --entity "Bahasa Inggris" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Bahasa Inggris adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Bahasa Inggris → Professional Skills |
| R3 Skill inti | ✗ | Bahasa Inggris bukan skill inti Project Manager: frekuensi 3 < 5 dan proporsi 4,4% < 5,0%. |
| R4 Skill pelengkap | ✗ | Bahasa Inggris tidak masuk 10 pelengkap teratas Project Manager: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `JST-82581028-S14` (jobstreet, tambahan): “**fluent in english**.”
- `WEB-0526-S02` (webdev_jobstreet, tambahan): “Familiarity with Agile development methodologies Excellent communication skills in **English** Willing to relocate to Singapore”

**Negatif: kandidat, bukan kebutuhan pasti: Trello** (`rsbp explain --role "Project Manager" --entity "Trello" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Trello diwarisi ke domain lewat rantai ISA: Trello → Project Management Tool → Project Management → Business & Management |
| R2 Teknologi implisit | ✓ | Trello hanya disimpulkan dari taksonomi (Trello → Project Management Tool → Project Management): domainnya dibutuhkan Project Manager, tetapi Trello tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Trello tidak masuk 10 pelengkap teratas Project Manager: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Trello pada entri Project Manager; justifikasinya rantai dan angka.

### Data Annotator

`rsbp explain --role "Data Annotator" --teks` · 16 entri ditetapkan ke Data Annotator: 16 dari judul lowongan.

**R3 skill inti: Anotasi Data** (`rsbp explain --role "Data Annotator" --entity "Anotasi Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Anotasi Data adalah bagian (PART_OF) dari domain Machine Learning & AI; rantainya: Anotasi Data → Machine Learning & AI → Data & AI |
| R3 Skill inti | ✓ | Anotasi Data muncul di 6 dari 16 entri Data Annotator (37,5%), memenuhi ambang frekuensi ≥ 6 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Anotasi Data sudah menjadi kebutuhan kuat Data Annotator (frekuensi 6), jadi bukan pelengkap. |

- `GLI-467d2f7a-T` (glints, tambahan): “['**Data Labeling**', 'Attention to Detail', 'Microsoft Office', 'Data Annotating', 'Problem Solving Skills']”
- `JST-76687885-S01` (jobstreet, tambahan): “**annotation** drives ai’s capabilities.”

**R4 pelengkap: Machine Learning** (`rsbp explain --role "Data Annotator" --entity "Machine Learning" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Machine Learning adalah bagian (PART_OF) dari domain Machine Learning & AI; rantainya: Machine Learning → Machine Learning & AI → Data & AI |
| R3 Skill inti | ✗ | Machine Learning bukan skill inti Data Annotator: frekuensi 0 < 6 dan proporsi 0,0% < 5,0%. |
| R4 Skill pelengkap | ✓ | Machine Learning berasosiasi kuat dengan kebutuhan kuat Data Annotator (Kecerdasan Buatan): jumlah NPMI 1 pemicu terkuat itu 0,4 (dari 1 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Machine Learning pada entri Data Annotator; justifikasinya rantai dan angka.

**Negatif: mengapa bukan skill inti: Ketelitian** (`rsbp explain --role "Data Annotator" --entity "Ketelitian" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Ketelitian adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Ketelitian → Professional Skills |
| R3 Skill inti | ✗ | Ketelitian bukan skill inti Data Annotator: frekuensi 2 < 6. |
| R4 Skill pelengkap | ✗ | Ketelitian tidak masuk 10 pelengkap teratas Data Annotator: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `GLI-467d2f7a-T` (glints, tambahan): “['Data Labeling', '**Attention to Detail**', 'Microsoft Office', 'Data Annotating', 'Problem Solving Skills']”
- `JST-76687885-S04` (jobstreet, tambahan): “you are a **meticulous** specialist ensuring the highest quality of data markup.”

**Negatif: kandidat, bukan kebutuhan pasti: TensorFlow** (`rsbp explain --role "Data Annotator" --entity "TensorFlow" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | TensorFlow diwarisi ke domain lewat rantai ISA: TensorFlow → ML Library → Machine Learning & AI → Data & AI |
| R2 Teknologi implisit | ✓ | TensorFlow hanya disimpulkan dari taksonomi (TensorFlow → ML Library → Machine Learning & AI): domainnya dibutuhkan Data Annotator, tetapi TensorFlow tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✓ | TensorFlow berasosiasi kuat dengan kebutuhan kuat Data Annotator (Kecerdasan Buatan): jumlah NPMI 1 pemicu terkuat itu 0,4 (dari 1 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut TensorFlow pada entri Data Annotator; justifikasinya rantai dan angka.

## 5. Gambar jalur penjelasan (Neo4j)

Peran terbesar irisan ini, **Data Analyst**, dengan kueri `graf_penjelasan_*` dari `cypher/50-penjelasan.cypher`
(parameter sama dengan tabel di atas). Tabel pendamping tiap gambar ada di berkas `.csv` dengan nama sama.

![Data Analyst · Microsoft Excel (teknologi)](../gambar/irisan/data-analyst-teknologi.png)

![Data Analyst · Analisis Data (skill)](../gambar/irisan/data-analyst-skill.png)

![Data Analyst · Matplotlib (pelengkap)](../gambar/irisan/data-analyst-pelengkap.png)

## 6. Posisi entitas irisan di jaringan (centrality dan komunitas)

56 dari 354 entitas jaringan berada di domain milik irisan ini. Sebaran komunitasnya:
komunitas 1: 30, komunitas 3: 16, komunitas 2: 5, komunitas 0: 4, komunitas 4: 1.

| Entitas | Label | Frekuensi | Degree centrality | Betweenness | PageRank | Komunitas |
|---|---|---:|---:|---:|---:|---:|
| Komunikasi | Skill | 685 | 0,660 | 0,0447 | 0,0229 | 3 |
| Analisis Data | Skill | 786 | 0,456 | 0,0158 | 0,0170 | 1 |
| Kerja Sama Tim | Skill | 566 | 0,550 | 0,0167 | 0,0146 | 3 |
| Pemecahan Masalah | Skill | 336 | 0,530 | 0,0194 | 0,0132 | 3 |
| Berpikir Analitis | Skill | 314 | 0,510 | 0,0131 | 0,0120 | 3 |
| Statistika | Skill | 302 | 0,314 | 0,0042 | 0,0081 | 1 |
| Bahasa Inggris | Skill | 201 | 0,473 | 0,0094 | 0,0077 | 3 |
| Metodologi Agile | Skill | 141 | 0,422 | 0,0073 | 0,0071 | 0 |
| Power BI | Technology | 139 | 0,329 | 0,0069 | 0,0067 | 1 |
| Microsoft Excel | Technology | 170 | 0,224 | 0,0079 | 0,0066 | 1 |

Tafsir: entitas irisan paling banyak berada di komunitas 1 (30 dari 56). Entitas dengan PageRank tertinggi adalah Komunikasi; entitas dengan betweenness tinggi menjadi jembatan ke komunitas lain, sedangkan entitas berfrekuensi tinggi tetapi berbetweenness rendah adalah kebutuhan inti yang terkumpul di satu komunitas.

## 7. Catatan justifikasi

Kesimpulan positif tanpa kalimat bukti non-test (justifikasinya hanya angka/rantai): Data Annotator · Machine Learning.


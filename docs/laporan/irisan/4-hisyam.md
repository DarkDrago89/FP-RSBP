# Irisan Infrastruktur & Keamanan (Hisyam): inferencing dan explanation

Peran: DevOps Engineer, Cloud Engineer, Security Engineer, Network & System Administrator, IT Support Specialist. Domain milik: DevOps, Cloud Computing, Networking & System Administration, Cybersecurity, IT Support. Aturan milik: R2 Teknologi implisit.
Dibangkitkan oleh `scripts/kerja_irisan.py` dari kamus beku v2 (impor Neo4j `75bd87253a232b1d`).
Aturan dihitung dengan cermin Python yang identik dengan Neo4j (`rsbp infer`: 113/113, 0 beda).

## 1. Semua aturan untuk peran irisan

| Peran | Entri | Skill inti (frekuensi) | Teknologi eksplisit teratas (bukti) | Eksplisit / kandidat | Pelengkap teratas (NPMI) |
|---|---:|---|---|:---:|---|
| DevOps Engineer | 56 | Monitoring Sistem (10), CI/CD (9), Deployment Aplikasi (9), Pengembangan Perangkat Lunak (9), Praktik DevOps (8), Komunikasi (7), Troubleshooting (4), Containerization (3), Dokumentasi Teknis (3), Keamanan Informasi (3), Kerja Sama Tim (3), Pemecahan Masalah (3), Pengujian Otomatis (3) | Git (9), Docker (8), AWS (4), Google Cloud Platform (3), Jenkins (3) | 12 / 23 | Kubernetes (2,9), Microsoft Azure (2,4), Komputasi Awan (2,0), RabbitMQ (1,8), MongoDB (1,7) |
| Cloud Engineer | 17 | Komunikasi (6), Komputasi Awan (5), Bahasa Inggris (3) | AWS (4), Google Cloud Platform (3), Microsoft Azure (3), Kubernetes (2), Grafana (1) | 6 / 29 | Kubernetes (1,9), Google BigQuery (1,8), Docker (1,8), Containerization (1,6), Apache Spark (1,5) |
| Security Engineer | 59 | Keamanan Informasi (24), Analisis Data (10), Deployment Aplikasi (4), Code Review (3), Kecerdasan Buatan (3), Manajemen Basis Data (3) | SIEM (4), Firewall (2), ISO 27001 (1), Splunk (1) | 4 / 24 | Arsitektur Microservices (1,0), Optimasi Performa Aplikasi (0,9), Pengujian Perangkat Lunak (0,9), Unit Testing (0,9), Google Cloud Platform (0,9) |
| Network & System Administrator | 66 | Administrasi Jaringan (22), Administrasi Server (12), Troubleshooting (10), Komunikasi (8), Pemeliharaan Aplikasi (6), Keamanan Informasi (5), Internet of Things (4) | Linux (13), Windows Server (7), LAN/WAN (7), Cisco (2), DNS (2) | 11 / 8 | Instalasi Perangkat (1,5), Pemecahan Masalah (1,3), Kemauan Belajar (1,2), MySQL (1,1), Monitoring Sistem (1,0) |
| IT Support Specialist | 84 | Instalasi Perangkat (47), Troubleshooting (23), Dukungan Teknis (21), Pemeliharaan Aplikasi (10) | Windows Server (2), Linux (1), Unix (1) | 3 / 16 | JavaScript (1,8), jQuery (1,6), PHP (1,6), Laravel (1,3), Bootstrap (1,3) |

## 2. Aturan milik irisan untuk semua peran: R2 Teknologi implisit

| Peran | Eksplisit | Kandidat | Eksplisit teratas (bukti) |
|---|---:|---:|---|
| AI/ML Engineer | 30 | 22 | Python (46), PyTorch (31), TensorFlow (30) |
| Backend Developer | 63 | 26 | Java (130), .NET (88), JavaScript (87) |
| Business Analyst | 1 | 8 | Jira (4) |
| Cloud Engineer | 6 | 29 | AWS (4), Google Cloud Platform (3), Microsoft Azure (3) |
| Data Analyst | 23 | 13 | Microsoft Excel (150), SQL (142), Power BI (88) |
| Data Annotator | 0 | 25 |  |
| Data Engineer | 38 | 11 | SQL (89), AWS (39), Apache Spark (33) |
| Data Scientist | 19 | 26 | Power BI (17), Tableau (15), Scikit-learn (12) |
| Database Administrator | 8 | 8 | SQL (16), MySQL (15), PostgreSQL (13) |
| DevOps Engineer | 12 | 23 | Git (9), Docker (8), AWS (4) |
| ERP Developer | 12 | 41 | Odoo (17), Salesforce (16), SAP (7) |
| Frontend Developer | 32 | 23 | JavaScript (126), React (116), HTML (114) |
| Full Stack Developer | 46 | 36 | HTML (52), CSS (46), React (42) |
| IT Consultant | 2 | 5 | SAP (2), Microsoft Dynamics (1) |
| IT Support Specialist | 3 | 16 | Windows Server (2), Linux (1), Unix (1) |
| Mobile Developer | 22 | 15 | Android (67), iOS (46), Java (39) |
| Network & System Administrator | 11 | 8 | Linux (13), Windows Server (7), LAN/WAN (7) |
| Project Manager | 2 | 7 | Jira (1), Confluence (1) |
| QA Engineer | 7 | 10 | Appium (2), Postman (1), Selenium (1) |
| Security Engineer | 4 | 24 | SIEM (4), Firewall (2), ISO 27001 (1) |
| Software Engineer | 59 | 30 | JavaScript (100), Java (80), SQL (65) |
| UI/UX Designer | 6 | 2 | Adobe Photoshop (22), Figma (13), Adobe Illustrator (11) |
| Web Developer | 31 | 35 | CSS (63), HTML (51), WordPress (30) |

## 3. Kesimpulan yang ditandai janggal

Pemeriksaan otomatis: peran kecil (< 60 entri), skill inti didominasi soft skill, pelengkap
berupa hub (degree centrality > 0,5), pelengkap dari satu pemicu, dan kandidat > 3× eksplisit.

- **DevOps Engineer**: Hanya 56 entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.
- **Cloud Engineer**: Hanya 17 entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.
- **Cloud Engineer**: Lebih dari separuh skill inti adalah soft skill (Komunikasi, Bahasa Inggris).
- **Cloud Engineer**: Kandidat (29) jauh melebihi teknologi eksplisit (6); domain peran lebar dibanding buktinya.
- **Security Engineer**: Hanya 59 entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.
- **Security Engineer**: Kandidat (24) jauh melebihi teknologi eksplisit (4); domain peran lebar dibanding buktinya.
- **Network & System Administrator**: Pelengkap lima besar yang berupa hub (degree centrality > 0,5): Pemecahan Masalah, MySQL.
- **IT Support Specialist**: Pelengkap lima besar yang berupa hub (degree centrality > 0,5): JavaScript.
- **IT Support Specialist**: Kandidat (16) jauh melebihi teknologi eksplisit (3); domain peran lebar dibanding buktinya.

Tinjauan manual:

- IT Support Specialist: pelengkap JavaScript, jQuery, PHP, Laravel, dan Bootstrap tidak relevan. Co-occurrence dihitung untuk seluruh korpus, bukan per peran: Troubleshooting dan Instalasi Perangkat juga muncul di daftar tag lowongan web. Ini batasan desain R4.
- Security Engineer: Analisis Data masuk skill inti (10 entri) dari frasa seperti analisis log di lowongan SOC; meragukan.
- Cloud Engineer: 17 entri; pelengkap Kubernetes, Docker, Containerization, dan BigQuery relevan (dengan jumlah lift: Redshift, BigQuery, dan Kinesis, layanan data cloud yang hanya relevan sebagian).
- R2: kandidat jauh melebihi eksplisit di Security dan Cloud Engineer karena domainnya lebar. Laporan wajib menyebut kandidat sebagai kandidat; kueri uji T40–T43 menjaga hal ini.

## 4. Penjelasan per peran

Untuk setiap peran: ringkasan (R5 penetapan peran) dan penjelasan beberapa entitas dengan aturan
berbeda, termasuk kesimpulan negatif (mengapa *bukan*). Kalimat split test tidak ditampilkan.

### DevOps Engineer

`rsbp explain --role "DevOps Engineer" --teks` · 56 entri ditetapkan ke DevOps Engineer: 33 dari domain dominan dari entitas yang ditemukan, 23 dari judul lowongan.

**R2 teknologi eksplisit: Git** (`rsbp explain --role "DevOps Engineer" --entity "Git" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Git diwarisi ke domain lewat rantai ISA: Git → Version Control → DevOps → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Git berada di bawah domain DevOps yang dibutuhkan DevOps Engineer (Git → Version Control → DevOps) DAN disebut bersama peran ini di 9 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Git sudah menjadi kebutuhan kuat DevOps Engineer (frekuensi 9), jadi bukan pelengkap. |

- `MEN-S0101` (mendeley, primer): “Pengelolaan versi dengan **Git**”
- `MEN-S0121` (mendeley, primer): “Mengelola versi kode menggunakan **Git** SourceTree”

**R3 skill inti: Monitoring Sistem** (`rsbp explain --role "DevOps Engineer" --entity "Monitoring Sistem" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Monitoring Sistem adalah bagian (PART_OF) dari domain DevOps; rantainya: Monitoring Sistem → DevOps → Infrastructure & Operations |
| R3 Skill inti | ✓ | Monitoring Sistem muncul di 10 dari 56 entri DevOps Engineer (17,9%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Monitoring Sistem sudah menjadi kebutuhan kuat DevOps Engineer (frekuensi 10), jadi bukan pelengkap. |

- `MEN-S0217` (mendeley, primer): “**Monitoring sistem** selama event berlangsung”
- `MEN-S0427` (mendeley, primer): “Melakukan **pemantauan sistem** dan menindaklanjuti alarm/error.”

**R4 pelengkap: Kubernetes** (`rsbp explain --role "DevOps Engineer" --entity "Kubernetes" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Kubernetes diwarisi ke domain lewat rantai ISA: Kubernetes → Container & Orchestration → DevOps → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Kubernetes berada di bawah domain DevOps yang dibutuhkan DevOps Engineer (Kubernetes → Container & Orchestration → DevOps) DAN disebut bersama peran ini di 2 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Kubernetes berasosiasi kuat dengan kebutuhan kuat DevOps Engineer (Docker, Containerization, Google Cloud Platform, Jenkins, Deployment Aplikasi): jumlah NPMI 5 pemicu terkuat itu 2,9 (dari 14 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `JST-82709114-S06` (jobstreet, tambahan): “(preferred) proficiency with large-scale ml systems orchestration using **kubernetes** and cloud-native technologies.”
- `WEB-0759-S06` (webdev_jobstreet, tambahan): “Currently we're looking for senior Dev Sec Ops engineer to help us with: Help us to maintain our development and production environment Work closely with engineers and product team to create an awesome solution Automate all repetitive tasks such as : Deployment, server provisioning, monitoring and alerting Securing Mekari's infrastructure Requirements: Passion as a problem solver Proactive, vigila”

**Negatif: mengapa bukan skill inti: Manajemen Basis Data** (`rsbp explain --role "DevOps Engineer" --entity "Manajemen Basis Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Manajemen Basis Data adalah bagian (PART_OF) dari domain Database; rantainya: Manajemen Basis Data → Database → Data & AI |
| R3 Skill inti | ✗ | Manajemen Basis Data bukan skill inti DevOps Engineer: frekuensi 2 < 3 dan proporsi 3,6% < 5,0%. |
| R4 Skill pelengkap | ✗ | Manajemen Basis Data tidak masuk 10 pelengkap teratas DevOps Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `WEB-2192-T` (webdev_linkedin, tambahan): “Communication, **Databases**, Documentation, English, Linux, MySQL, Reliability, SQL, Site Reliability Engineering, and Troubleshooting”
- `WEB-2215-T` (webdev_linkedin, tambahan): “CLI, Containerization, **Database Management** System (DBMS), DevOps, Linux, Microservices, Scripting, Shell Scripting, Software Build, and Software Development”

**Negatif: kandidat, bukan kebutuhan pasti: Microsoft Azure** (`rsbp explain --role "DevOps Engineer" --entity "Microsoft Azure" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Microsoft Azure diwarisi ke domain lewat rantai ISA: Microsoft Azure → Cloud Platform → Cloud Computing → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Microsoft Azure hanya disimpulkan dari taksonomi (Microsoft Azure → Cloud Platform → Cloud Computing): domainnya dibutuhkan DevOps Engineer, tetapi Microsoft Azure tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✓ | Microsoft Azure berasosiasi kuat dengan kebutuhan kuat DevOps Engineer (Google Cloud Platform, AWS, Containerization, CI/CD, Deployment Aplikasi): jumlah NPMI 5 pemicu terkuat itu 2,4 (dari 15 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Microsoft Azure pada entri DevOps Engineer; justifikasinya rantai dan angka.

### Cloud Engineer

`rsbp explain --role "Cloud Engineer" --teks` · 17 entri ditetapkan ke Cloud Engineer: 13 dari judul lowongan, 4 dari domain dominan dari entitas yang ditemukan.

**R2 teknologi eksplisit: AWS** (`rsbp explain --role "Cloud Engineer" --entity "AWS" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | AWS diwarisi ke domain lewat rantai ISA: AWS → Cloud Platform → Cloud Computing → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | AWS berada di bawah domain Cloud Computing yang dibutuhkan Cloud Engineer (AWS → Cloud Platform → Cloud Computing) DAN disebut bersama peran ini di 4 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | AWS sudah menjadi kebutuhan kuat Cloud Engineer (frekuensi 4), jadi bukan pelengkap. |

- `MEN-S0172` (mendeley, primer): “Mendesain dan mengatur infrastruktur **AWS** services seperti SRDS”
- `MEN-S0180` (mendeley, primer): “Meneliti infrastruktur cloud terutama **AWS** services seperti SRDS and CloudFront”

**R3 skill inti: Komunikasi** (`rsbp explain --role "Cloud Engineer" --entity "Komunikasi" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Komunikasi adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Komunikasi → Professional Skills |
| R3 Skill inti | ✓ | Komunikasi muncul di 6 dari 17 entri Cloud Engineer (35,3%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Komunikasi sudah menjadi kebutuhan kuat Cloud Engineer (frekuensi 6), jadi bukan pelengkap. |

- `WEB-0404-S03` (webdev_jobstreet, tambahan): “Minimum base skills and other technical skills required – J Query, Bootstrap, SAS S, E S6( Ecmascript 6), Node.js, Java Good **communication** and team handling skills Good analytical and presentation skills Knowledge on software architecture and multiple project methodologies: waterfall , agile, scrum, et al.”
- `WEB-2249-T` (webdev_linkedin, tambahan): “Budgetary Responsibilities, Budgeting, Business Case Development, Business Case Preparation, Business Process Improvement, Cloud Computing, **Communication**, English, Negotiation, and Team Building”

**R4 pelengkap: Kubernetes** (`rsbp explain --role "Cloud Engineer" --entity "Kubernetes" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Kubernetes diwarisi ke domain lewat rantai ISA: Kubernetes → Container & Orchestration → DevOps → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Kubernetes berada di bawah domain DevOps yang dibutuhkan Cloud Engineer (Kubernetes → Container & Orchestration → DevOps) DAN disebut bersama peran ini di 2 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Kubernetes berasosiasi kuat dengan kebutuhan kuat Cloud Engineer (Google Cloud Platform, AWS, Microsoft Azure, Komputasi Awan, Bahasa Inggris): jumlah NPMI 5 pemicu terkuat itu 1,9 (dari 6 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-2421-T` (webdev_linkedin, tambahan): “Cloud Administration, English, Grafana, Interpersonal Communication, Interpersonal Skills, **Kubernetes**, Linux, Private Clouds, Team Leadership, and Team Management”
- `WEB-2502-T` (webdev_linkedin, tambahan): “Cloud Security, Continuous Integration and Continuous Delivery (CI/CD), Google Cloud Platform (GCP), Google **Kubernetes** Engine (GKE), Kubernetes, Microsoft Azure, Proof of Concept, Public Cloud, Storage Area Network (SAN), and Virtual Private Network (VPN)”

**Negatif: mengapa bukan skill inti: Administrasi Jaringan** (`rsbp explain --role "Cloud Engineer" --entity "Administrasi Jaringan" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Administrasi Jaringan adalah bagian (PART_OF) dari domain Networking & System Administration; rantainya: Administrasi Jaringan → Networking & System Administration → Infrastructure & Operations |
| R3 Skill inti | ✗ | Administrasi Jaringan bukan skill inti Cloud Engineer: frekuensi 1 < 3. |
| R4 Skill pelengkap | ✗ | Administrasi Jaringan tidak masuk 10 pelengkap teratas Cloud Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `WEB-2366-T` (webdev_linkedin, tambahan): “Business Requirements, Cloud Computing, Cloud Development, Cloud Infrastructure, Communication, Computer Science, Data Center Management, Design Documents, English, and **IT Infrastructure** Design”

**Negatif: kandidat, bukan kebutuhan pasti: Git** (`rsbp explain --role "Cloud Engineer" --entity "Git" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Git diwarisi ke domain lewat rantai ISA: Git → Version Control → DevOps → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Git hanya disimpulkan dari taksonomi (Git → Version Control → DevOps): domainnya dibutuhkan Cloud Engineer, tetapi Git tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Git tidak masuk 10 pelengkap teratas Cloud Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Git pada entri Cloud Engineer; justifikasinya rantai dan angka.

### Security Engineer

`rsbp explain --role "Security Engineer" --teks` · 59 entri ditetapkan ke Security Engineer: 39 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan.

**R2 teknologi eksplisit: SIEM** (`rsbp explain --role "Security Engineer" --entity "SIEM" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | SIEM diwarisi ke domain lewat rantai ISA: SIEM → Security Tool → Cybersecurity → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | SIEM berada di bawah domain Cybersecurity yang dibutuhkan Security Engineer (SIEM → Security Tool → Cybersecurity) DAN disebut bersama peran ini di 4 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | SIEM sudah menjadi kebutuhan kuat Security Engineer (frekuensi 4), jadi bukan pelengkap. |

- `MEN-S0504` (mendeley, primer): “Melakukan triase lanjutan terhadap alert dari sistem **SIEM**/XDR dan menentukan tingkat keparahan insiden.”
- `MEN-S0508` (mendeley, primer): “Melakukan tuning terhadap aturan deteksi pada platform **SIEM**/XDR.”

**R3 skill inti: Keamanan Informasi** (`rsbp explain --role "Security Engineer" --entity "Keamanan Informasi" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Keamanan Informasi adalah bagian (PART_OF) dari domain Cybersecurity; rantainya: Keamanan Informasi → Cybersecurity → Infrastructure & Operations |
| R3 Skill inti | ✓ | Keamanan Informasi muncul di 24 dari 59 entri Security Engineer (40,7%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Keamanan Informasi sudah menjadi kebutuhan kuat Security Engineer (frekuensi 24), jadi bukan pelengkap. |

- `MEN-S0086` (mendeley, primer): “Memahami proses **keamanan data**”
- `MEN-S0094` (mendeley, primer): “Performa **keamanan aplikasi**”

**R4 pelengkap: Arsitektur Microservices** (`rsbp explain --role "Security Engineer" --entity "Arsitektur Microservices" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Arsitektur Microservices adalah bagian (PART_OF) dari domain Backend; rantainya: Arsitektur Microservices → Backend → Software Development |
| R3 Skill inti | ✗ | Arsitektur Microservices bukan skill inti Security Engineer: frekuensi 0 < 3 dan proporsi 0,0% < 5,0%. |
| R4 Skill pelengkap | ✓ | Arsitektur Microservices berasosiasi kuat dengan kebutuhan kuat Security Engineer (Code Review, Manajemen Basis Data, Deployment Aplikasi): jumlah NPMI 3 pemicu terkuat itu 1,0 (dari 3 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Arsitektur Microservices pada entri Security Engineer; justifikasinya rantai dan angka.

**Negatif: mengapa bukan skill inti: Kerja Sama Tim** (`rsbp explain --role "Security Engineer" --entity "Kerja Sama Tim" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Kerja Sama Tim adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Kerja Sama Tim → Professional Skills |
| R3 Skill inti | ✗ | Kerja Sama Tim bukan skill inti Security Engineer: frekuensi 2 < 3 dan proporsi 3,4% < 5,0%. |
| R4 Skill pelengkap | ✗ | Kerja Sama Tim tidak masuk 10 pelengkap teratas Security Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `JST-83378515-S34` (jobstreet, tambahan): “deploy digital analytics solution on data operation to strengthen **collaboration** across region 10.&nbsp;&nbsp;”
- `JST-83477712-S06` (jobstreet, tambahan): “**berkoordinasi** dengan tim ti untuk meningkatkan keamanan data dan sistem informasi di seluruh operasi bisnis requirements teknik informatika/teknologi informasi dengan setidaknya 3 tahun pengalaman di bidang terkait memiliki pengetahuan tentang uu pdp, gdpr, dan peraturan perlindungan data pengalaman dalam merancang dan menerapkan kebijakan perlindungan data pribadi memiliki pemahaman dan penga”

**Negatif: kandidat, bukan kebutuhan pasti: Linux** (`rsbp explain --role "Security Engineer" --entity "Linux" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Linux diwarisi ke domain lewat rantai ISA: Linux → Operating System → Networking & System Administration → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Linux hanya disimpulkan dari taksonomi (Linux → Operating System → Networking & System Administration): domainnya dibutuhkan Security Engineer, tetapi Linux tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Linux tidak masuk 10 pelengkap teratas Security Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Linux pada entri Security Engineer; justifikasinya rantai dan angka.

### Network & System Administrator

`rsbp explain --role "Network & System Administrator" --teks` · 66 entri ditetapkan ke Network & System Administrator: 38 dari domain dominan dari entitas yang ditemukan, 28 dari judul lowongan.

**R2 teknologi eksplisit: Linux** (`rsbp explain --role "Network & System Administrator" --entity "Linux" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Linux diwarisi ke domain lewat rantai ISA: Linux → Operating System → Networking & System Administration → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Linux berada di bawah domain Networking & System Administration yang dibutuhkan Network & System Administrator (Linux → Operating System → Networking & System Administration) DAN disebut bersama peran ini di 13 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Linux sudah menjadi kebutuhan kuat Network & System Administrator (frekuensi 13), jadi bukan pelengkap. |

- `MEN-S0398` (mendeley, primer): “Melakukan pemeliharaan Server Windows dan **Linux** server”
- `MEN-S0602` (mendeley, primer): “Melakukan instalasi, konfigurasi, dan pemeliharaan server hosting (**Linux**/Windows) dan VPS.”

**R3 skill inti: Administrasi Jaringan** (`rsbp explain --role "Network & System Administrator" --entity "Administrasi Jaringan" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Administrasi Jaringan adalah bagian (PART_OF) dari domain Networking & System Administration; rantainya: Administrasi Jaringan → Networking & System Administration → Infrastructure & Operations |
| R3 Skill inti | ✓ | Administrasi Jaringan muncul di 22 dari 66 entri Network & System Administrator (33,3%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Administrasi Jaringan sudah menjadi kebutuhan kuat Network & System Administrator (frekuensi 22), jadi bukan pelengkap. |

- `MEN-S0224` (mendeley, primer): “Mandiri melakukan **instalasi jaringan**”
- `MEN-S0239` (mendeley, primer): “Mengelola melakukan pemeliharaan **jaringan komputer** berbasis Cisco”

**R4 pelengkap: Instalasi Perangkat** (`rsbp explain --role "Network & System Administrator" --entity "Instalasi Perangkat" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Instalasi Perangkat adalah bagian (PART_OF) dari domain IT Support; rantainya: Instalasi Perangkat → IT Support → Infrastructure & Operations |
| R3 Skill inti | ✗ | Instalasi Perangkat bukan skill inti Network & System Administrator: frekuensi 2 < 3 dan proporsi 3,0% < 5,0%. |
| R4 Skill pelengkap | ✓ | Instalasi Perangkat berasosiasi kuat dengan kebutuhan kuat Network & System Administrator (Pemeliharaan Aplikasi, Windows Server, Administrasi Jaringan, Troubleshooting, Keamanan Informasi): jumlah NPMI 5 pemicu terkuat itu 1,5 (dari 6 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `MEN-S0602` (mendeley, primer): “Melakukan **instalasi**, konfigurasi, dan pemeliharaan server hosting (Linux/Windows) dan VPS.”
- `MEN-S0707` (mendeley, primer): “Mampu **instalasi** dan konfigurasi Mikrotik, Cisco dan Sistem Operasi”

**Negatif: mengapa bukan skill inti: Berpikir Analitis** (`rsbp explain --role "Network & System Administrator" --entity "Berpikir Analitis" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Berpikir Analitis adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Berpikir Analitis → Professional Skills |
| R3 Skill inti | ✗ | Berpikir Analitis bukan skill inti Network & System Administrator: proporsi 4,5% < 5,0%. |
| R4 Skill pelengkap | ✗ | Berpikir Analitis sudah menjadi kebutuhan kuat Network & System Administrator (frekuensi 3), jadi bukan pelengkap. |

- `WEB-2043-T` (webdev_linkedin, tambahan): “**Analytical Skills**, Communication, Heterogeneous Environments, IT Operations, Kubernetes, Networking, Query Languages, Scripting, Systems Engineering, and Troubleshooting”
- `WEB-2363-T` (webdev_linkedin, tambahan): “**Analytical Skills**, Communication, Communication Training, Oral Communication, Root Cause, Scripting, Server Configuration, System Administration, Systems Engineering, and Troubleshooting”

**Negatif: kandidat, bukan kebutuhan pasti: Apache HTTP Server** (`rsbp explain --role "Network & System Administrator" --entity "Apache HTTP Server" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Apache HTTP Server diwarisi ke domain lewat rantai ISA: Apache HTTP Server → Web Server → Networking & System Administration → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Apache HTTP Server hanya disimpulkan dari taksonomi (Apache HTTP Server → Web Server → Networking & System Administration): domainnya dibutuhkan Network & System Administrator, tetapi Apache HTTP Server tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Apache HTTP Server tidak masuk 10 pelengkap teratas Network & System Administrator: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Apache HTTP Server pada entri Network & System Administrator; justifikasinya rantai dan angka.

### IT Support Specialist

`rsbp explain --role "IT Support Specialist" --teks` · 84 entri ditetapkan ke IT Support Specialist: 74 dari domain dominan dari entitas yang ditemukan, 7 dari sebutan peran di kalimat, 3 dari judul lowongan.

**R2 teknologi eksplisit: Windows Server** (`rsbp explain --role "IT Support Specialist" --entity "Windows Server" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Windows Server diwarisi ke domain lewat rantai ISA: Windows Server → Operating System → Networking & System Administration → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Windows Server berada di bawah domain Networking & System Administration yang dibutuhkan IT Support Specialist (Windows Server → Operating System → Networking & System Administration) DAN disebut bersama peran ini di 2 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Windows Server tidak masuk 10 pelengkap teratas IT Support Specialist: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `MEN-S0557` (mendeley, primer): “mengimplementasikan troubleshooting hardware (PC/Laptop) dan software (**Windows**, Ms. Office).”
- `WEB-0075-S01` (webdev_jobstreet, tambahan): “IT/computer major preferred Have created websites based on HTML, CS S, or JavaScript Understand PHP and MYSQL programming Understand software installation on **Windows**”

**R3 skill inti: Instalasi Perangkat** (`rsbp explain --role "IT Support Specialist" --entity "Instalasi Perangkat" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Instalasi Perangkat adalah bagian (PART_OF) dari domain IT Support; rantainya: Instalasi Perangkat → IT Support → Infrastructure & Operations |
| R3 Skill inti | ✓ | Instalasi Perangkat muncul di 47 dari 84 entri IT Support Specialist (56,0%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Instalasi Perangkat sudah menjadi kebutuhan kuat IT Support Specialist (frekuensi 47), jadi bukan pelengkap. |

- `MEN-S0210` (mendeley, primer): “melakukan **instalasi software** hardware”
- `MEN-S0215` (mendeley, primer): “Melakukan pemeliharaan **instalasi** layanan berbasis fiber optik”

**R4 pelengkap: JavaScript** (`rsbp explain --role "IT Support Specialist" --entity "JavaScript" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | JavaScript diwarisi ke domain lewat rantai ISA: JavaScript → Programming Language → Software Development |
| R2 Teknologi implisit | ✗ | JavaScript tidak berada di bawah domain yang dibutuhkan IT Support Specialist (IT Support, Networking & System Administration), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | JavaScript berasosiasi kuat dengan kebutuhan kuat IT Support Specialist (CSS, HTML, MySQL, Debugging, Troubleshooting): jumlah NPMI 5 pemicu terkuat itu 1,8 (dari 5 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0075-S01` (webdev_jobstreet, tambahan): “IT/computer major preferred Have created websites based on HTML, CS S, or **JavaScript** Understand PHP and MYSQL programming Understand software installation on Windows”
- `WEB-0953-T` (webdev_techinasia, tambahan): “accounting enterprise software c mysql java **javascript** technical support html css”

**Negatif: mengapa bukan skill inti: Administrasi Jaringan** (`rsbp explain --role "IT Support Specialist" --entity "Administrasi Jaringan" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Administrasi Jaringan adalah bagian (PART_OF) dari domain Networking & System Administration; rantainya: Administrasi Jaringan → Networking & System Administration → Infrastructure & Operations |
| R3 Skill inti | ✗ | Administrasi Jaringan bukan skill inti IT Support Specialist: proporsi 3,6% < 5,0%. |
| R4 Skill pelengkap | ✗ | Administrasi Jaringan sudah menjadi kebutuhan kuat IT Support Specialist (frekuensi 3), jadi bukan pelengkap. |

- `MEN-S0407` (mendeley, primer): “Menyediakan dukungan teknis untuk hardware, software dan **konektivitas**”
- `MEN-S0550` (mendeley, primer): “Hardware & Infrastruktur: Instalasi, perawatan, troubleshooting PC, printer, scanner, barcode reader, **perangkat jaringan**.”

**Negatif: kandidat, bukan kebutuhan pasti: Apache HTTP Server** (`rsbp explain --role "IT Support Specialist" --entity "Apache HTTP Server" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Apache HTTP Server diwarisi ke domain lewat rantai ISA: Apache HTTP Server → Web Server → Networking & System Administration → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ | Apache HTTP Server hanya disimpulkan dari taksonomi (Apache HTTP Server → Web Server → Networking & System Administration): domainnya dibutuhkan IT Support Specialist, tetapi Apache HTTP Server tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Apache HTTP Server tidak masuk 10 pelengkap teratas IT Support Specialist: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Apache HTTP Server pada entri IT Support Specialist; justifikasinya rantai dan angka.

## 5. Gambar jalur penjelasan (Neo4j)

Peran terbesar irisan ini, **IT Support Specialist**, dengan kueri `graf_penjelasan_*` dari `cypher/50-penjelasan.cypher`
(parameter sama dengan tabel di atas). Tabel pendamping tiap gambar ada di berkas `.csv` dengan nama sama.

![IT Support Specialist · Windows Server (teknologi)](../gambar/irisan/it-support-specialist-teknologi.png)

![IT Support Specialist · Instalasi Perangkat (skill)](../gambar/irisan/it-support-specialist-skill.png)

![IT Support Specialist · JavaScript (pelengkap)](../gambar/irisan/it-support-specialist-pelengkap.png)

## 6. Posisi entitas irisan di jaringan (centrality dan komunitas)

64 dari 354 entitas jaringan berada di domain milik irisan ini. Sebaran komunitasnya:
komunitas 0: 42, komunitas 1: 11, komunitas 2: 8, komunitas 3: 3.

| Entitas | Label | Frekuensi | Degree centrality | Betweenness | PageRank | Komunitas |
|---|---|---:|---:|---:|---:|---:|
| Git | Technology | 206 | 0,510 | 0,0298 | 0,0119 | 2 |
| AWS | Technology | 151 | 0,465 | 0,0210 | 0,0087 | 1 |
| Keamanan Informasi | Skill | 135 | 0,422 | 0,0175 | 0,0060 | 0 |
| Google Cloud Platform | Technology | 89 | 0,368 | 0,0057 | 0,0059 | 1 |
| Deployment Aplikasi | Skill | 145 | 0,397 | 0,0050 | 0,0058 | 1 |
| Microsoft Azure | Technology | 89 | 0,351 | 0,0110 | 0,0053 | 1 |
| Troubleshooting | Skill | 143 | 0,394 | 0,0081 | 0,0053 | 0 |
| Linux | Technology | 86 | 0,397 | 0,0173 | 0,0051 | 0 |
| Kubernetes | Technology | 54 | 0,334 | 0,0087 | 0,0044 | 0 |
| Docker | Technology | 60 | 0,323 | 0,0054 | 0,0043 | 0 |

Tafsir: entitas irisan paling banyak berada di komunitas 0 (42 dari 64). Entitas dengan PageRank tertinggi adalah Git; entitas dengan betweenness tinggi menjadi jembatan ke komunitas lain, sedangkan entitas berfrekuensi tinggi tetapi berbetweenness rendah adalah kebutuhan inti yang terkumpul di satu komunitas.

## 7. Catatan justifikasi

Kesimpulan positif tanpa kalimat bukti non-test (justifikasinya hanya angka/rantai): Security Engineer · Arsitektur Microservices.


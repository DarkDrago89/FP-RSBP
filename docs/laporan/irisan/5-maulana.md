# Irisan Rekayasa PL & Enterprise (Maulana): inferencing dan explanation

Peran: Software Engineer, Mobile Developer, QA Engineer, ERP Developer, IT Consultant. Domain milik: Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development. Aturan milik: R4 Skill pelengkap.
Dibangkitkan oleh `scripts/kerja_irisan.py` dari kamus beku v2 (impor Neo4j `75bd87253a232b1d`).
Aturan dihitung dengan cermin Python yang identik dengan Neo4j (`rsbp infer`: 113/113, 0 beda).

## 1. Semua aturan untuk peran irisan

| Peran | Entri | Skill inti (frekuensi) | Teknologi eksplisit teratas (bukti) | Eksplisit / kandidat | Pelengkap teratas (lift) |
|---|---:|---|---|:---:|---|
| Software Engineer | 912 | Pengembangan Perangkat Lunak (186), Komunikasi (87), Kerja Sama Tim (55), Pemecahan Masalah (47), Pemrograman Berorientasi Objek (46) | JavaScript (100), Java (80), SQL (65), PHP (65), C# (56) | 59 / 30 | C (312,5), AJAX (298,5), CodeIgniter (259,1), JSON (249,9), Bootstrap (243,6) |
| Mobile Developer | 401 | Pengembangan Aplikasi Mobile (85), Pengembangan Perangkat Lunak (65) | Android (67), iOS (46), Java (39), Flutter (30), Kotlin (29) | 22 / 15 | Objective-C (406,9), XML (211,7), Dart (181,7), AJAX (168,3), jQuery (156,9) |
| QA Engineer | 51 | Pengujian Perangkat Lunak (19), Penyusunan Test Case (15), Komunikasi (5), Pengujian Otomatis (4), Debugging (3), Dokumentasi Teknis (3), Pemeliharaan Aplikasi (3), Pengembangan Perangkat Lunak (3) | Appium (2), Postman (1), Selenium (1), Mockito (1), Cucumber (1) | 7 / 10 | Praktik DevOps (121,6), Jest (63,9), Troubleshooting (28,9), Postman (28,3), Code Review (26,9) |
| ERP Developer | 171 | Pengembangan Perangkat Lunak (19), Sistem ERP (18), Komunikasi (12) | Odoo (17), Salesforce (16), SAP (7), ABAP (6), Laravel (4) | 12 / 41 | Phabricator (150,6), SOAP (114,6), CodeIgniter (108,6), jQuery (103,3), AJAX (96,5) |
| IT Consultant | 246 | Analisis Data (36), Kecerdasan Buatan (36), Komunikasi (26), Kerja Sama Tim (15) | SAP (2), Microsoft Dynamics (1) | 2 / 5 | Hugging Face (434,9), Amazon Redshift (352,4), Google Cloud Platform (171,1), Google BigQuery (160,0), Amazon EMR (146,1) |

## 2. Aturan milik irisan untuk semua peran: R4 Skill pelengkap

| Peran | Lima pelengkap teratas (jumlah lift) |
|---|---|
| AI/ML Engineer | Keras (543,7), OpenCV (334,9), XGBoost (330,0), OpenAI API (151,0), Pandas (125,5) |
| Backend Developer | AJAX (235,2), MongoDB (230,3), Hibernate (220,0), RabbitMQ (210,8), JSON (210,7) |
| Business Analyst | Jira (90,7), Odoo (85,6), Jenkins (48,2), Arsitektur Perangkat Lunak (43,2), Confluence (41,3) |
| Cloud Engineer | Amazon Redshift (113,6), Google BigQuery (104,9), Amazon Kinesis (104,0), Containerization (84,8), Kubernetes (76,3) |
| Data Analyst | Matplotlib (197,6), Google Sheets (195,9), Google Workspace (190,6), SAS (180,3), Metabase (179,4) |
| Data Annotator | Hugging Face (21,6), LangChain (20,2), OpenAI API (13,5), Amazon SageMaker (11,6), Computer Vision (10,6) |
| Data Engineer | Amazon Redshift (504,8), Apache Hive (451,6), dbt (341,5), Kafka (270,0), Talend (239,6) |
| Data Scientist | Matplotlib (186,9), Looker (164,4), SAS (152,8), Streamlit (149,4), Looker Studio (130,1) |
| Database Administrator | Cassandra (106,6), Struts (92,8), Jenkins (92,6), Redis (79,7), Optimasi Query (76,0) |
| DevOps Engineer | Kubernetes (329,2), Virtualisasi (254,3), GitLab (181,0), Microsoft Azure (157,9), Penyusunan Test Case (124,0) |
| ERP Developer | Phabricator (150,6), SOAP (114,6), CodeIgniter (108,6), jQuery (103,3), AJAX (96,5) |
| Frontend Developer | AJAX (251,6), Firebase (220,7), Webpack (216,4), CodeIgniter (202,7), XML (197,0) |
| Full Stack Developer | AJAX (277,6), Bootstrap (254,6), CodeIgniter (245,0), XML (227,0), JSON (225,8) |
| IT Consultant | Hugging Face (434,9), Amazon Redshift (352,4), Google Cloud Platform (171,1), Google BigQuery (160,0), Amazon EMR (146,1) |
| IT Support Specialist | jQuery (48,0), AJAX (45,2), Sass (43,8), Bootstrap (40,1), Tailwind CSS (36,9) |
| Mobile Developer | Objective-C (406,9), XML (211,7), Dart (181,7), AJAX (168,3), jQuery (156,9) |
| Network & System Administrator | Bash (80,6), Unix (70,6), Instalasi Perangkat (58,4), SIEM (48,0), Firewall (43,2) |
| Project Manager | Jira (50,4), Jenkins (48,7), JSON (44,3), Confluence (41,3), CodeIgniter (39,8) |
| QA Engineer | Praktik DevOps (121,6), Jest (63,9), Troubleshooting (28,9), Postman (28,3), Code Review (26,9) |
| Security Engineer | Firewall (43,2), Arsitektur Microservices (35,1), Unit Testing (30,4), Jenkins (24,5), Optimasi Performa Aplikasi (24,0) |
| Software Engineer | C (312,5), AJAX (298,5), CodeIgniter (259,1), JSON (249,9), Bootstrap (243,6) |
| UI/UX Designer | Canva (194,2), WordPress (41,7), Riset Pengguna (25,7), Microsoft Office (25,6), JavaScript (20,0) |
| Web Developer | AJAX (277,6), Bootstrap (275,7), CodeIgniter (245,0), Sass (225,6), JSON (190,0) |

## 3. Kesimpulan yang ditandai janggal

Pemeriksaan otomatis: peran kecil (< 60 entri), skill inti didominasi soft skill, pelengkap
berupa hub (degree centrality > 0,5), pelengkap dari satu pemicu, dan kandidat > 3× eksplisit.

- **Software Engineer**: Lebih dari separuh skill inti adalah soft skill (Komunikasi, Kerja Sama Tim, Pemecahan Masalah).
- **QA Engineer**: Hanya 51 entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.
- **QA Engineer**: Pelengkap lima besar dari satu pemicu saja (lift tinggi tetapi dukungan sempit): Jest.
- **ERP Developer**: Kandidat (41) jauh melebihi teknologi eksplisit (12); domain peran lebar dibanding buktinya.

Tinjauan manual:

- IT Consultant: profilnya bergeser ke data/AI (skill inti Analisis Data dan Kecerdasan Buatan) karena pola judul baru "solutions architect" memindahkan 31 entri. Perlu disebut di laporan.
- ERP Developer: Phabricator sebagai pelengkap teratas tanpa kalimat bukti non-test berasal dari satu lowongan; tidak relevan.
- Mobile Developer: Objective-C, Dart, dan XML sesuai.
- Software Engineer: tiga dari lima skill inti adalah soft skill; wajar untuk lowongan berjudul umum.
- Justifikasi lemah: bidang studi pada syarat pendidikan ("degree in ... software engineering") terbaca sebagai skill, pola yang sama dengan tinjauan evidence.

## 4. Penjelasan per peran

Untuk setiap peran: ringkasan (R5 penetapan peran) dan penjelasan beberapa entitas dengan aturan
berbeda, termasuk kesimpulan negatif (mengapa *bukan*). Kalimat split test tidak ditampilkan.

### Software Engineer

`rsbp explain --role "Software Engineer" --teks` · 912 entri ditetapkan ke Software Engineer: 887 dari judul lowongan, 25 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: JavaScript** (`rsbp explain --role "Software Engineer" --entity "JavaScript" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | JavaScript diwarisi ke domain lewat rantai ISA: JavaScript → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | JavaScript berada di bawah domain Programming Language yang dibutuhkan Software Engineer (JavaScript → Programming Language) DAN disebut bersama peran ini di 100 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | JavaScript sudah menjadi kebutuhan kuat Software Engineer (frekuensi 100), jadi bukan pelengkap. |

- `WEB-0043-S04` (webdev_jobstreet, tambahan): “NE T , C#, SQL Server, HTML, CS S and **JavaScript** frameworks Experienced in designing, coding and testing web applications and supporting web services for apps Knowledge in mobile app programming (iOS or Android) and support, especially in backend services and various mobile notifications is advantageous Knowledge of Web API programming is advantageous MSSQL Reporting Services / Enterprise Repo”
- `WEB-0056-S01` (webdev_jobstreet, tambahan): “Bachelor of Information Technology / Computer Science / Information Systems Minimum has one year of working experience in related field Expertise in V B.net, Php, **Java script**, Database sql & Nosql Have good algorithm, analytical, and systematic skills, able to complete tasks in tight deadlines Ability to write technical reports Ability to lead, organize and manage risk Passion for problem-solv”

**R3 skill inti: Pengembangan Perangkat Lunak** (`rsbp explain --role "Software Engineer" --entity "Pengembangan Perangkat Lunak" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pengembangan Perangkat Lunak adalah bagian (PART_OF) dari domain Software Development; rantainya: Pengembangan Perangkat Lunak → Software Development |
| R3 Skill inti | ✓ | Pengembangan Perangkat Lunak muncul di 186 dari 912 entri Software Engineer (20,4%), memenuhi ambang frekuensi ≥ 15 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pengembangan Perangkat Lunak sudah menjadi kebutuhan kuat Software Engineer (frekuensi 186), jadi bukan pelengkap. |

- `JST-82553955-S11` (jobstreet, tambahan): “what we're looking for: a bachelor’s or master’s degree in computer science, data science, artificial intelligence, **software engineering**, or a related technical field is a strong bonus.”
- `JST-83070662-S06` (jobstreet, tambahan): “**software development**: understanding of software engineering principles, version control (git), and ci/cd pipelines bachelor’s degree in computer science, information technology, artificial intelligence, data science, or a related field.”

**R4 pelengkap: C** (`rsbp explain --role "Software Engineer" --entity "C" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | C diwarisi ke domain lewat rantai ISA: C → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | C berada di bawah domain Programming Language yang dibutuhkan Software Engineer (C → Programming Language) DAN disebut bersama peran ini di 5 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | C berasosiasi kuat dengan kebutuhan kuat Software Engineer (C++, C#, Python, Java, Pengembangan Perangkat Lunak): jumlah lift 312,5, artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0171-S02` (webdev_jobstreet, tambahan): “Net Core/ C#/ **C**/ C++/ Delphi ) - is a must Mandatory strong fundamentals and experience in Object orientation concepts and data structures Mandatory understanding true Scrum/ Sprint/ Agile/ Lean development culture and spirit Enthusiastic in coding & interest in learning new technologies Desirable to have experience in TD D and test automation frameworks like Robot Framework Desirable to have ”
- `WEB-0182-S02` (webdev_jobstreet, tambahan): “Responsibilities : Bachelor's degree in information technology Minimum Experiences is 2 years Advanced knowledge of programming languages ​​for mobile applications : JavaScript, HTML, CS S, Java, **C**/ C++, PH P, Python, Dart, etc Knowledge of software systems and frameworks for mobile application development Familiar with Agile development technologies Ability to learn new languages ​​and techno”

**Negatif: mengapa bukan skill inti: Bahasa Inggris** (`rsbp explain --role "Software Engineer" --entity "Bahasa Inggris" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Bahasa Inggris adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Bahasa Inggris → Professional Skills |
| R3 Skill inti | ✗ | Bahasa Inggris bukan skill inti Software Engineer: proporsi 4,8% < 5,0%. |
| R4 Skill pelengkap | ✗ | Bahasa Inggris sudah menjadi kebutuhan kuat Software Engineer (frekuensi 44), jadi bukan pelengkap. |

- `WEB-0045-S01` (webdev_jobstreet, tambahan): “Communicating to third parties regarding API integration Communicating to OJ K regarding the source code and development of the application Establishing business relationships with third parties, especially in the IT sector Can be a bridge in explaining the process of coding, development, and source code to superiors abroad (**English**/ Mandarin) Be able to explain product development both intern”
- `WEB-0065-S04` (webdev_jobstreet, tambahan): “Bachelor's Degree in Computer Science or equivalent from a reputable university Excellent understanding of at least one of the following languages: Javascript, Ruby, or Python Some understanding of Git Grit to learn & adapt to new concepts/technologies Humility to accept & give constructive, critical feedback Proficient verbal and written **English** skills”

**Negatif: kandidat, bukan kebutuhan pasti: R** (`rsbp explain --role "Software Engineer" --entity "R" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | R diwarisi ke domain lewat rantai ISA: R → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | R hanya disimpulkan dari taksonomi (R → Programming Language): domainnya dibutuhkan Software Engineer, tetapi R tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | R tidak masuk 10 pelengkap teratas Software Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

- Tidak ada kalimat non-test yang menyebut R pada entri Software Engineer; justifikasinya rantai dan angka.

### Mobile Developer

`rsbp explain --role "Mobile Developer" --teks` · 401 entri ditetapkan ke Mobile Developer: 380 dari judul lowongan, 18 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Android** (`rsbp explain --role "Mobile Developer" --entity "Android" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Android diwarisi ke domain lewat rantai ISA: Android → Mobile Platform → Mobile Development → Software Development |
| R2 Teknologi implisit | ✓ | Android berada di bawah domain Mobile Development yang dibutuhkan Mobile Developer (Android → Mobile Platform → Mobile Development) DAN disebut bersama peran ini di 67 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Android sudah menjadi kebutuhan kuat Mobile Developer (frekuensi 67), jadi bukan pelengkap. |

- `MEN-S0112` (mendeley, primer): “Membantu pengembangan aplikasi **Android** menggunakan Kotlin/Java”
- `MEN-S0387` (mendeley, primer): “Mendukung pengembangan aplikasi berbasis web dan mobile (Java, PHP, **Android**).”

**R3 skill inti: Pengembangan Aplikasi Mobile** (`rsbp explain --role "Mobile Developer" --entity "Pengembangan Aplikasi Mobile" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pengembangan Aplikasi Mobile adalah bagian (PART_OF) dari domain Mobile Development; rantainya: Pengembangan Aplikasi Mobile → Mobile Development → Software Development |
| R3 Skill inti | ✓ | Pengembangan Aplikasi Mobile muncul di 85 dari 401 entri Mobile Developer (21,2%), memenuhi ambang frekuensi ≥ 9 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pengembangan Aplikasi Mobile sudah menjadi kebutuhan kuat Mobile Developer (frekuensi 85), jadi bukan pelengkap. |

- `MEN-S0081` (mendeley, primer): “Melakukan Development **Aplikasi Android**/Ios”
- `MEN-S0117` (mendeley, primer): “Mengikuti tren terbaru dalam **pengembangan aplikasi mobile**”

**R4 pelengkap: Objective-C** (`rsbp explain --role "Mobile Developer" --entity "Objective-C" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Objective-C diwarisi ke domain lewat rantai ISA: Objective-C → Mobile Development → Software Development; Objective-C → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | Objective-C berada di bawah domain Mobile Development, Programming Language yang dibutuhkan Mobile Developer (Objective-C → Mobile Development) DAN disebut bersama peran ini di 8 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Objective-C berasosiasi kuat dengan kebutuhan kuat Mobile Developer (Swift, iOS, Pola Arsitektur MVC/MVVM, Pengembangan Aplikasi Mobile, Pemrograman Berorientasi Objek): jumlah lift 406,9, artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0504-S01` (webdev_jobstreet, tambahan): “1+ years experience developing software applications Experience with Angular 1.5 Be proficient with **Objective- C** Demonstrated expertise with Apple's iOS SD K ( Cocoa, Cocoa Touch, etc.) Experience using RESTful APIs to integrate mobile applications to server side systems Working knowledge of HTML5, CSS3, and Javascript a plus Clear understanding of software development best practices Experienc”
- `WEB-0512-S01` (webdev_jobstreet, tambahan): “Responsibilities : Very good experience with **Objective- C** and iOS SDK Good working knowledge in Cocoa Touch Experience with memory management and caching mechanisms specific to mobile devices Experience working with iOS frameworks such as Core Data, Core Animation, Core Graphics and Core Text”

**Negatif: mengapa bukan skill inti: Debugging** (`rsbp explain --role "Mobile Developer" --entity "Debugging" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Debugging adalah bagian (PART_OF) dari domain Software Development; rantainya: Debugging → Software Development |
| R3 Skill inti | ✗ | Debugging bukan skill inti Mobile Developer: proporsi 5,0% < 5,0%. |
| R4 Skill pelengkap | ✗ | Debugging sudah menjadi kebutuhan kuat Mobile Developer (frekuensi 20), jadi bukan pelengkap. |

- `WEB-0062-S05` (webdev_jobstreet, tambahan): “Good **debugging** skills.”
- `WEB-0211-S01` (webdev_jobstreet, tambahan): “in development of high performance and highly custom UI app in Flutter while concerning devices and OS fragmentation to practicing clean code and good pattern or architecture work on **bug fixing** and improving application performance”

**Negatif: kandidat, bukan kebutuhan pasti: R** (`rsbp explain --role "Mobile Developer" --entity "R" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | R diwarisi ke domain lewat rantai ISA: R → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | R hanya disimpulkan dari taksonomi (R → Programming Language): domainnya dibutuhkan Mobile Developer, tetapi R tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | R tidak masuk 10 pelengkap teratas Mobile Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

- Tidak ada kalimat non-test yang menyebut R pada entri Mobile Developer; justifikasinya rantai dan angka.

### QA Engineer

`rsbp explain --role "QA Engineer" --teks` · 51 entri ditetapkan ke QA Engineer: 26 dari judul lowongan, 24 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Appium** (`rsbp explain --role "QA Engineer" --entity "Appium" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Appium diwarisi ke domain lewat rantai ISA: Appium → Testing Tool → Quality Assurance → Software Development |
| R2 Teknologi implisit | ✓ | Appium berada di bawah domain Quality Assurance yang dibutuhkan QA Engineer (Appium → Testing Tool → Quality Assurance) DAN disebut bersama peran ini di 2 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Appium tidak masuk 10 pelengkap teratas QA Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

- `WEB-2233-T` (webdev_linkedin, tambahan): “**Appium**, Communication, Performance Testing, Quality Assurance, Regression Testing, Selenium WebDriver, Test Automation, Test Cases, Test Management, and Written Communication”
- `WEB-2422-T` (webdev_linkedin, tambahan): “**Appium**, Communication, Cucumber, Git, Regression Testing, Software Development, Software Testing, Test Execution, Test Methodologies, and TestNG”

**R3 skill inti: Pengujian Perangkat Lunak** (`rsbp explain --role "QA Engineer" --entity "Pengujian Perangkat Lunak" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pengujian Perangkat Lunak adalah bagian (PART_OF) dari domain Quality Assurance; rantainya: Pengujian Perangkat Lunak → Quality Assurance → Software Development |
| R3 Skill inti | ✓ | Pengujian Perangkat Lunak muncul di 19 dari 51 entri QA Engineer (37,3%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pengujian Perangkat Lunak sudah menjadi kebutuhan kuat QA Engineer (frekuensi 19), jadi bukan pelengkap. |

- `MEN-S0129` (mendeley, primer): “**Melakukan testing** and membuat dokumentasi teknis”
- `MEN-S0402` (mendeley, primer): “**Melakukan Pengujian** Pada Perangkat BTS Untuk Kesalahan Teknis”

**R4 pelengkap: Praktik DevOps** (`rsbp explain --role "QA Engineer" --entity "Praktik DevOps" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Praktik DevOps adalah bagian (PART_OF) dari domain DevOps; rantainya: Praktik DevOps → DevOps → Infrastructure & Operations |
| R3 Skill inti | ✗ | Praktik DevOps bukan skill inti QA Engineer: frekuensi 0 < 3 dan proporsi 0,0% < 5,0%. |
| R4 Skill pelengkap | ✓ | Praktik DevOps berasosiasi kuat dengan kebutuhan kuat QA Engineer (Pengujian Otomatis, Pengembangan Perangkat Lunak, Komunikasi): jumlah lift 121,6, artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Praktik DevOps pada entri QA Engineer; justifikasinya rantai dan angka.

**Negatif: mengapa bukan skill inti: Berpikir Analitis** (`rsbp explain --role "QA Engineer" --entity "Berpikir Analitis" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Berpikir Analitis adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Berpikir Analitis → Professional Skills |
| R3 Skill inti | ✗ | Berpikir Analitis bukan skill inti QA Engineer: frekuensi 2 < 3 dan proporsi 3,9% < 5,0%. |
| R4 Skill pelengkap | ✗ | Berpikir Analitis tidak masuk 10 pelengkap teratas QA Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

- `JST-82413070-S07` (jobstreet, tambahan): “**kemampuan analisis** data yang kuat dan keterampilan dalam penggunaan tools analisis seperti sql, excel, knime dan tools visualisasi seperti tableau atau power bi.”
- `WEB-2369-T` (webdev_linkedin, tambahan): “API Testing, Automation, Communication, Computer Science, **Critical Thinking**, Problem Solving, Product Testing, QA Automation, Quality Assurance, and Test Procedures”

**Negatif: kandidat, bukan kebutuhan pasti: Jest** (`rsbp explain --role "QA Engineer" --entity "Jest" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Jest diwarisi ke domain lewat rantai ISA: Jest → Testing Tool → Quality Assurance → Software Development |
| R2 Teknologi implisit | ✓ | Jest hanya disimpulkan dari taksonomi (Jest → Testing Tool → Quality Assurance): domainnya dibutuhkan QA Engineer, tetapi Jest tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✓ | Jest berasosiasi kuat dengan kebutuhan kuat QA Engineer (Pengujian Perangkat Lunak): jumlah lift 63,9, artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Jest pada entri QA Engineer; justifikasinya rantai dan angka.

### ERP Developer

`rsbp explain --role "ERP Developer" --teks` · 171 entri ditetapkan ke ERP Developer: 162 dari judul lowongan, 9 dari domain dominan dari entitas yang ditemukan.

**R2 teknologi eksplisit: Odoo** (`rsbp explain --role "ERP Developer" --entity "Odoo" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Odoo diwarisi ke domain lewat rantai ISA: Odoo → ERP & CRM Platform → Enterprise Systems → Business & Management |
| R2 Teknologi implisit | ✓ | Odoo berada di bawah domain Enterprise Systems yang dibutuhkan ERP Developer (Odoo → ERP & CRM Platform → Enterprise Systems) DAN disebut bersama peran ini di 17 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Odoo sudah menjadi kebutuhan kuat ERP Developer (frekuensi 17), jadi bukan pelengkap. |

- `MEN-S0696` (mendeley, primer): “Mengembangkan aplikasi ERP dengan framework **Odoo** CE”
- `MEN-S0699` (mendeley, primer): “menerapkan sistem **Odoo** CE”

**R3 skill inti: Pengembangan Perangkat Lunak** (`rsbp explain --role "ERP Developer" --entity "Pengembangan Perangkat Lunak" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pengembangan Perangkat Lunak adalah bagian (PART_OF) dari domain Software Development; rantainya: Pengembangan Perangkat Lunak → Software Development |
| R3 Skill inti | ✓ | Pengembangan Perangkat Lunak muncul di 19 dari 171 entri ERP Developer (11,1%), memenuhi ambang frekuensi ≥ 4 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pengembangan Perangkat Lunak sudah menjadi kebutuhan kuat ERP Developer (frekuensi 19), jadi bukan pelengkap. |

- `MEN-S0696` (mendeley, primer): “**Mengembangkan aplikasi** ERP dengan framework Odoo CE”
- `WEB-0048-S01` (webdev_jobstreet, tambahan): “D3/ S1 on Informatics Engineering and its kind GP A Minimum is 2.75 Minimum 1-3 years experience as Technical consultant with ERP solution (more preferred Microsoft B C) Having experience on Microsoft **Programming** such as : .net, vb, c# or web programming Having programming skills Business Central via Visual Studio Code (having skills on Power Apps, Power Automate, and Power B I is more preferr”

**R4 pelengkap: Phabricator** (`rsbp explain --role "ERP Developer" --entity "Phabricator" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Phabricator diwarisi ke domain lewat rantai ISA: Phabricator → Project Management Tool → Project Management → Business & Management |
| R2 Teknologi implisit | ✗ | Phabricator tidak berada di bawah domain yang dibutuhkan ERP Developer (Backend, Enterprise Systems), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | Phabricator berasosiasi kuat dengan kebutuhan kuat ERP Developer (Basis Data Relasional, Pengembangan Perangkat Lunak): jumlah lift 150,6, artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Phabricator pada entri ERP Developer; justifikasinya rantai dan angka.

**Negatif: mengapa bukan skill inti: Analisis Kebutuhan** (`rsbp explain --role "ERP Developer" --entity "Analisis Kebutuhan" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Analisis Kebutuhan adalah bagian (PART_OF) dari domain Business Analysis; rantainya: Analisis Kebutuhan → Business Analysis → Business & Management |
| R3 Skill inti | ✗ | Analisis Kebutuhan bukan skill inti ERP Developer: proporsi 4,1% < 5,0%. |
| R4 Skill pelengkap | ✗ | Analisis Kebutuhan sudah menjadi kebutuhan kuat ERP Developer (frekuensi 7), jadi bukan pelengkap. |

- `WEB-0653-S01` (webdev_jobstreet, tambahan): “Analyze in an open Agile/ Scrum environment the **business requirements** and convert these into features in production.”
- `WEB-0740-S12` (webdev_jobstreet, tambahan): “In this role, you'll get to: Manage stakeholders across multiple teams to design **business requirements**, translate the requirements into detailed technical specifications that result in effective, scalable, and reliable solutions.”

**Negatif: kandidat, bukan kebutuhan pasti: REST API** (`rsbp explain --role "ERP Developer" --entity "REST API" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | REST API diwarisi ke domain lewat rantai ISA: REST API → API & Integration → Backend → Software Development |
| R2 Teknologi implisit | ✓ | REST API hanya disimpulkan dari taksonomi (REST API → API & Integration → Backend): domainnya dibutuhkan ERP Developer, tetapi REST API tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | REST API tidak masuk 10 pelengkap teratas ERP Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

- Tidak ada kalimat non-test yang menyebut REST API pada entri ERP Developer; justifikasinya rantai dan angka.

### IT Consultant

`rsbp explain --role "IT Consultant" --teks` · 246 entri ditetapkan ke IT Consultant: 246 dari judul lowongan.

**R2 teknologi eksplisit: SAP** (`rsbp explain --role "IT Consultant" --entity "SAP" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | SAP diwarisi ke domain lewat rantai ISA: SAP → ERP & CRM Platform → Enterprise Systems → Business & Management |
| R2 Teknologi implisit | ✓ | SAP berada di bawah domain Enterprise Systems yang dibutuhkan IT Consultant (SAP → ERP & CRM Platform → Enterprise Systems) DAN disebut bersama peran ini di 2 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | SAP tidak masuk 10 pelengkap teratas IT Consultant: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

- `WEB-2351-T` (webdev_linkedin, tambahan): “Application Configuration, Business Engagement, Communication, Financial Systems, Fitting, Problem Solving, Project Delivery, **SAP** Products, Spoken English, and Statutory Accounting Principles (SAP)”

**R3 skill inti: Analisis Data** (`rsbp explain --role "IT Consultant" --entity "Analisis Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Analisis Data adalah bagian (PART_OF) dari domain Data Analytics; rantainya: Analisis Data → Data Analytics → Data & AI |
| R3 Skill inti | ✓ | Analisis Data muncul di 36 dari 246 entri IT Consultant (14,6%), memenuhi ambang frekuensi ≥ 5 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Analisis Data sudah menjadi kebutuhan kuat IT Consultant (frekuensi 36), jadi bukan pelengkap. |

- `JST-81434816-S06` (jobstreet, tambahan): “visit us at https://www.softwareone.com/en the role we are seeking a highly skilled and experienced&nbsp;solution architect – **data analytics** &amp;”
- `JST-81434816-S07` (jobstreet, tambahan): “ai&nbsp;to join our team and play a crucial role in designing and implementing **data analytics** &amp;”

**R4 pelengkap: Hugging Face** (`rsbp explain --role "IT Consultant" --entity "Hugging Face" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Hugging Face diwarisi ke domain lewat rantai ISA: Hugging Face → ML Library → Machine Learning & AI → Data & AI |
| R2 Teknologi implisit | ✗ | Hugging Face tidak berada di bawah domain yang dibutuhkan IT Consultant (Business Analysis, Enterprise Systems), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | Hugging Face berasosiasi kuat dengan kebutuhan kuat IT Consultant (OpenAI API, Generative AI, Kecerdasan Buatan): jumlah lift 434,9, artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `JST-83116449-S09` (jobstreet, tambahan): “this role does not require deep ai development expertise, but it does require a strong interest in genai technologies (e.g., openai, **hugging face**) and solid azure cloud experience.”
- `JST-83116449-S24` (jobstreet, tambahan): “stay current with genai trends: continuously stay up-to-date on the rapidly evolving genai landscape – from new azure ai services and openai model updates to emerging tools on **hugging face**.”

**Negatif: mengapa bukan skill inti: Generative AI** (`rsbp explain --role "IT Consultant" --entity "Generative AI" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Generative AI adalah bagian (PART_OF) dari domain Machine Learning & AI; rantainya: Generative AI → Machine Learning & AI → Data & AI |
| R3 Skill inti | ✗ | Generative AI bukan skill inti IT Consultant: proporsi 4,9% < 5,0%. |
| R4 Skill pelengkap | ✗ | Generative AI sudah menjadi kebutuhan kuat IT Consultant (frekuensi 12), jadi bukan pelengkap. |

- `JST-83116449-S06` (jobstreet, tambahan): “visit us at https://www.softwareone.com/en the role as an ai solutions consultant focusing on **generative ai** (genai) in a presales capacity, you will serve as a trusted advisor to our clients and sales team.”
- `JST-83116449-S07` (jobstreet, tambahan): “in this client-facing role, you help customers explore and define use cases for our **genai** solutions running on microsoft azure.”

**Negatif: kandidat, bukan kebutuhan pasti: Odoo** (`rsbp explain --role "IT Consultant" --entity "Odoo" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Odoo diwarisi ke domain lewat rantai ISA: Odoo → ERP & CRM Platform → Enterprise Systems → Business & Management |
| R2 Teknologi implisit | ✓ | Odoo hanya disimpulkan dari taksonomi (Odoo → ERP & CRM Platform → Enterprise Systems): domainnya dibutuhkan IT Consultant, tetapi Odoo tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Odoo tidak masuk 10 pelengkap teratas IT Consultant: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Odoo pada entri IT Consultant; justifikasinya rantai dan angka.

## 5. Gambar jalur penjelasan (Neo4j)

Peran terbesar irisan ini, **Software Engineer**, dengan kueri `graf_penjelasan_*` dari `cypher/50-penjelasan.cypher`
(parameter sama dengan tabel di atas). Tabel pendamping tiap gambar ada di berkas `.csv` dengan nama sama.

![Software Engineer · JavaScript (teknologi)](../gambar/irisan/software-engineer-teknologi.png)

![Software Engineer · Pengembangan Perangkat Lunak (skill)](../gambar/irisan/software-engineer-skill.png)

![Software Engineer · C (pelengkap)](../gambar/irisan/software-engineer-pelengkap.png)

## 6. Posisi entitas irisan di jaringan (centrality dan komunitas)

145 dari 354 entitas jaringan berada di domain milik irisan ini. Sebaran komunitasnya:
komunitas 0: 64, komunitas 2: 61, komunitas 3: 10, komunitas 1: 9, komunitas 5: 1.

| Entitas | Label | Frekuensi | Degree centrality | Betweenness | PageRank | Komunitas |
|---|---|---:|---:|---:|---:|---:|
| JavaScript | Technology | 539 | 0,564 | 0,0296 | 0,0265 | 2 |
| Pengembangan Perangkat Lunak | Skill | 702 | 0,612 | 0,0314 | 0,0263 | 0 |
| Python | Technology | 433 | 0,609 | 0,0361 | 0,0212 | 1 |
| CSS | Technology | 376 | 0,527 | 0,0180 | 0,0207 | 2 |
| HTML | Technology | 370 | 0,527 | 0,0181 | 0,0199 | 2 |
| Java | Technology | 372 | 0,609 | 0,0328 | 0,0182 | 0 |
| PHP | Technology | 318 | 0,499 | 0,0118 | 0,0160 | 2 |
| Pengembangan Backend | Skill | 312 | 0,448 | 0,0090 | 0,0124 | 2 |
| React | Technology | 263 | 0,402 | 0,0060 | 0,0116 | 2 |
| Pengembangan Frontend | Skill | 253 | 0,402 | 0,0052 | 0,0101 | 2 |

Tafsir: entitas irisan paling banyak berada di komunitas 0 (64 dari 145). Entitas dengan PageRank tertinggi adalah JavaScript; entitas dengan betweenness tinggi menjadi jembatan ke komunitas lain, sedangkan entitas berfrekuensi tinggi tetapi berbetweenness rendah adalah kebutuhan inti yang terkumpul di satu komunitas.

## 7. Catatan justifikasi

Kesimpulan positif tanpa kalimat bukti non-test (justifikasinya hanya angka/rantai): QA Engineer · Praktik DevOps; ERP Developer · Phabricator.


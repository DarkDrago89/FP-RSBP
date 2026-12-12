# Irisan Rekayasa PL & Enterprise (Maulana): inferencing dan explanation

Peran: Software Engineer, Mobile Developer, QA Engineer, ERP Developer, IT Consultant. Domain milik: Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development. Aturan milik: R4 Skill pelengkap.
Dibangkitkan oleh `scripts/kerja_irisan.py` dari kamus beku v2 (impor Neo4j `75bd87253a232b1d`).
Aturan dihitung dengan cermin Python yang identik dengan Neo4j (`rsbp infer`: 113/113, 0 beda).

## 1. Semua aturan untuk peran irisan

| Peran | Entri | Skill inti (frekuensi) | Teknologi eksplisit teratas (bukti) | Eksplisit / kandidat | Pelengkap teratas (NPMI) |
|---|---:|---|---|:---:|---|
| Software Engineer | 912 | Pengembangan Perangkat Lunak (186), Komunikasi (87), Kerja Sama Tim (55), Pemecahan Masalah (47), Pemrograman Berorientasi Objek (46) | JavaScript (100), Java (80), SQL (65), PHP (65), C# (56) | 59 / 30 | Bootstrap (2,5), Vue.js (2,4), CodeIgniter (2,4), AJAX (2,3), Hibernate (2,3) |
| Mobile Developer | 401 | Pengembangan Aplikasi Mobile (85), Pengembangan Perangkat Lunak (65) | Android (67), iOS (46), Java (39), Flutter (30), Kotlin (29) | 22 / 15 | Objective-C (2,6), jQuery (2,4), XML (2,3), Bootstrap (2,2), Sass (2,2) |
| QA Engineer | 51 | Pengujian Perangkat Lunak (19), Penyusunan Test Case (15), Komunikasi (5), Pengujian Otomatis (4), Debugging (3), Dokumentasi Teknis (3), Pemeliharaan Aplikasi (3), Pengembangan Perangkat Lunak (3) | Appium (2), Postman (1), Selenium (1), Mockito (1), Cucumber (1) | 7 / 10 | Troubleshooting (1,2), Code Review (1,1), Clean Code (1,1), Deployment Aplikasi (0,9), Unit Testing (0,9) |
| ERP Developer | 171 | Pengembangan Perangkat Lunak (19), Sistem ERP (18), Komunikasi (12) | Odoo (17), Salesforce (16), SAP (7), ABAP (6), Laravel (4) | 12 / 41 | jQuery (2,5), MySQL (2,4), CodeIgniter (2,1), Bootstrap (2,1), React (2,0) |
| IT Consultant | 246 | Analisis Data (36), Kecerdasan Buatan (36), Komunikasi (26), Kerja Sama Tim (15) | SAP (2), Microsoft Dynamics (1) | 2 / 5 | Amazon Redshift (2,7), Google Cloud Platform (2,5), Google BigQuery (2,1), Apache Spark (2,0), Apache Airflow (2,0) |

## 2. Aturan milik irisan untuk semua peran: R4 Skill pelengkap

| Peran | Lima pelengkap teratas (jumlah NPMI) |
|---|---|
| AI/ML Engineer | Keras (2,8), OpenAI API (1,9), Apache Spark (1,9), Hadoop (1,9), R (1,9) |
| Backend Developer | jQuery (2,5), MongoDB (2,4), Hibernate (2,3), Bootstrap (2,2), CodeIgniter (2,2) |
| Business Analyst | Arsitektur Perangkat Lunak (1,3), Statistika (1,3), Microsoft Excel (1,2), Python (1,2), Clean Code (1,1) |
| Cloud Engineer | Kubernetes (1,9), Google BigQuery (1,8), Docker (1,8), Containerization (1,6), Apache Spark (1,5) |
| Data Analyst | Matplotlib (2,3), Google Sheets (2,3), Metabase (2,2), SAS (2,1), Looker (2,1) |
| Data Annotator | Machine Learning (0,4), Hugging Face (0,4), Generative AI (0,4), Computer Vision (0,4), OpenAI API (0,4) |
| Data Engineer | Amazon Redshift (2,9), Apache Hive (2,8), Kafka (2,5), Power BI (2,4), dbt (2,4) |
| Data Scientist | Microsoft Excel (2,3), Matplotlib (2,3), Looker Studio (2,1), Looker (2,1), SAS (2,1) |
| Database Administrator | Optimasi Query (1,8), Redis (1,8), Jenkins (1,8), Basis Data Relasional (1,8), Node.js (1,7) |
| DevOps Engineer | Kubernetes (2,9), Microsoft Azure (2,4), Komputasi Awan (2,0), RabbitMQ (1,8), MongoDB (1,7) |
| ERP Developer | jQuery (2,5), MySQL (2,4), CodeIgniter (2,1), Bootstrap (2,1), React (2,0) |
| Frontend Developer | Laravel (2,4), AJAX (2,3), Firebase (2,3), CodeIgniter (2,3), Pengembangan Full Stack (2,1) |
| Full Stack Developer | Bootstrap (2,5), CodeIgniter (2,4), Hibernate (2,3), AJAX (2,2), Sass (2,2) |
| IT Consultant | Amazon Redshift (2,7), Google Cloud Platform (2,5), Google BigQuery (2,1), Apache Spark (2,0), Apache Airflow (2,0) |
| IT Support Specialist | JavaScript (1,8), jQuery (1,6), PHP (1,6), Laravel (1,3), Bootstrap (1,3) |
| Mobile Developer | Objective-C (2,6), jQuery (2,4), XML (2,3), Bootstrap (2,2), Sass (2,2) |
| Network & System Administrator | Instalasi Perangkat (1,5), Pemecahan Masalah (1,3), Kemauan Belajar (1,2), MySQL (1,1), Monitoring Sistem (1,0) |
| Project Manager | CSS (1,7), HTML (1,7), MySQL (1,5), JSON (1,5), jQuery (1,5) |
| QA Engineer | Troubleshooting (1,2), Code Review (1,1), Clean Code (1,1), Deployment Aplikasi (0,9), Unit Testing (0,9) |
| Security Engineer | Arsitektur Microservices (1,0), Optimasi Performa Aplikasi (0,9), Pengujian Perangkat Lunak (0,9), Unit Testing (0,9), Google Cloud Platform (0,9) |
| Software Engineer | Bootstrap (2,5), Vue.js (2,4), CodeIgniter (2,4), AJAX (2,3), Hibernate (2,3) |
| UI/UX Designer | JavaScript (0,9), WordPress (0,8), HTML (0,8), CSS (0,8), Microsoft Office (0,7) |
| Web Developer | Bootstrap (2,5), CodeIgniter (2,4), AJAX (2,2), Sass (2,2), MongoDB (2,2) |

## 3. Kesimpulan yang ditandai janggal

Pemeriksaan otomatis: peran kecil (< 60 entri), skill inti didominasi soft skill, pelengkap
berupa hub (degree centrality > 0,5), pelengkap dari satu pemicu, dan kandidat > 3× eksplisit.

- **Software Engineer**: Lebih dari separuh skill inti adalah soft skill (Komunikasi, Kerja Sama Tim, Pemecahan Masalah).
- **QA Engineer**: Hanya 51 entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.
- **ERP Developer**: Pelengkap lima besar yang berupa hub (degree centrality > 0,5): MySQL.
- **ERP Developer**: Kandidat (41) jauh melebihi teknologi eksplisit (12); domain peran lebar dibanding buktinya.

Tinjauan manual:

- IT Consultant: profilnya bergeser ke data/AI (skill inti Analisis Data dan Kecerdasan Buatan) karena pola judul baru "solutions architect" memindahkan 31 entri. Perlu disebut di laporan.
- ERP Developer: dengan jumlah lift pelengkap teratasnya Phabricator dari satu lowongan; dengan NPMI lima pemicu terkuat Phabricator hilang, diganti jQuery, MySQL, CodeIgniter, Bootstrap, dan React (pelengkap web umum).
- Mobile Developer: Objective-C tetap pelengkap teratas dan sesuai; jQuery, Bootstrap, dan Sass lebih cocok untuk web (co-occurrence global).
- R4: skor kini jumlah NPMI lima pemicu terkuat (perbaikan efek AJAX). Neo4j dan cermin Python identik untuk 1150 baris pelengkap; 113/113 kueri uji lolos.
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

**R4 pelengkap: Bootstrap** (`rsbp explain --role "Software Engineer" --entity "Bootstrap" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Bootstrap diwarisi ke domain lewat rantai ISA: Bootstrap → Web Markup & Styling → Frontend → Software Development |
| R2 Teknologi implisit | ✗ | Bootstrap tidak berada di bawah domain yang dibutuhkan Software Engineer (Backend, Database, Programming Language), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | Bootstrap berasosiasi kuat dengan kebutuhan kuat Software Engineer (jQuery, CSS, JavaScript, HTML, REST API): jumlah NPMI 5 pemicu terkuat itu 2,5 (dari 27 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0214-S01` (webdev_jobstreet, tambahan): “Have a minimum educational background of S1 in the IT field Have experience in developing database-based web applications Have a good understanding of object oriented programming techniques Have a good understanding of AS P.net / MV C, C#, HTML5, CS S, and JavaScript (jquery , jquery mobile, Angular J S, **Bootstrap**) Have a good understanding of writing and coding SQL statements (SQL Server / D ”
- `WEB-0225-S01` (webdev_jobstreet, tambahan): “As Developer Lead in Collection department, you would be responsible for leading a team of developers to build, maintain, and improve web applications used for call center management, field agent management, quality assurance and escalation Candidate must possess at least a Bachelor's Degree3+ years experience as software developer Experience in **Bootstrap**, PH, JavaScript, Python Have technical”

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
| R4 Skill pelengkap | ✗ | R tidak masuk 10 pelengkap teratas Software Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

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
| R4 Skill pelengkap | ✓ | Objective-C berasosiasi kuat dengan kebutuhan kuat Mobile Developer (Swift, iOS, Pola Arsitektur MVC/MVVM, Pengembangan Aplikasi Mobile, Pemrograman Berorientasi Objek): jumlah NPMI 5 pemicu terkuat itu 2,6 (dari 6 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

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
| R4 Skill pelengkap | ✗ | R tidak masuk 10 pelengkap teratas Mobile Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut R pada entri Mobile Developer; justifikasinya rantai dan angka.

### QA Engineer

`rsbp explain --role "QA Engineer" --teks` · 51 entri ditetapkan ke QA Engineer: 26 dari judul lowongan, 24 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Appium** (`rsbp explain --role "QA Engineer" --entity "Appium" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Appium diwarisi ke domain lewat rantai ISA: Appium → Testing Tool → Quality Assurance → Software Development |
| R2 Teknologi implisit | ✓ | Appium berada di bawah domain Quality Assurance yang dibutuhkan QA Engineer (Appium → Testing Tool → Quality Assurance) DAN disebut bersama peran ini di 2 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Appium tidak masuk 10 pelengkap teratas QA Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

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

**R4 pelengkap: Troubleshooting** (`rsbp explain --role "QA Engineer" --entity "Troubleshooting" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Troubleshooting adalah bagian (PART_OF) dari domain IT Support; rantainya: Troubleshooting → IT Support → Infrastructure & Operations |
| R3 Skill inti | ✗ | Troubleshooting bukan skill inti QA Engineer: frekuensi 0 < 3 dan proporsi 0,0% < 5,0%. |
| R4 Skill pelengkap | ✓ | Troubleshooting berasosiasi kuat dengan kebutuhan kuat QA Engineer (Debugging, Dokumentasi Teknis, Pengujian Perangkat Lunak, Komunikasi, Pemeliharaan Aplikasi): jumlah NPMI 5 pemicu terkuat itu 1,2 (dari 6 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Troubleshooting pada entri QA Engineer; justifikasinya rantai dan angka.

**Negatif: mengapa bukan skill inti: Berpikir Analitis** (`rsbp explain --role "QA Engineer" --entity "Berpikir Analitis" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Berpikir Analitis adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Berpikir Analitis → Professional Skills |
| R3 Skill inti | ✗ | Berpikir Analitis bukan skill inti QA Engineer: frekuensi 2 < 3 dan proporsi 3,9% < 5,0%. |
| R4 Skill pelengkap | ✗ | Berpikir Analitis tidak masuk 10 pelengkap teratas QA Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `JST-82413070-S07` (jobstreet, tambahan): “**kemampuan analisis** data yang kuat dan keterampilan dalam penggunaan tools analisis seperti sql, excel, knime dan tools visualisasi seperti tableau atau power bi.”
- `WEB-2369-T` (webdev_linkedin, tambahan): “API Testing, Automation, Communication, Computer Science, **Critical Thinking**, Problem Solving, Product Testing, QA Automation, Quality Assurance, and Test Procedures”

**Negatif: kandidat, bukan kebutuhan pasti: Jest** (`rsbp explain --role "QA Engineer" --entity "Jest" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Jest diwarisi ke domain lewat rantai ISA: Jest → Testing Tool → Quality Assurance → Software Development |
| R2 Teknologi implisit | ✓ | Jest hanya disimpulkan dari taksonomi (Jest → Testing Tool → Quality Assurance): domainnya dibutuhkan QA Engineer, tetapi Jest tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Jest tidak masuk 10 pelengkap teratas QA Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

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

**R4 pelengkap: jQuery** (`rsbp explain --role "ERP Developer" --entity "jQuery" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | jQuery diwarisi ke domain lewat rantai ISA: jQuery → Frontend Framework → Frontend → Software Development |
| R2 Teknologi implisit | ✗ | jQuery tidak berada di bawah domain yang dibutuhkan ERP Developer (Backend, Enterprise Systems), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | jQuery berasosiasi kuat dengan kebutuhan kuat ERP Developer (CSS, JavaScript, HTML, PHP, Laravel): jumlah NPMI 5 pemicu terkuat itu 2,5 (dari 14 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut jQuery pada entri ERP Developer; justifikasinya rantai dan angka.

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
| R4 Skill pelengkap | ✗ | REST API tidak masuk 10 pelengkap teratas ERP Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut REST API pada entri ERP Developer; justifikasinya rantai dan angka.

### IT Consultant

`rsbp explain --role "IT Consultant" --teks` · 246 entri ditetapkan ke IT Consultant: 246 dari judul lowongan.

**R2 teknologi eksplisit: SAP** (`rsbp explain --role "IT Consultant" --entity "SAP" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | SAP diwarisi ke domain lewat rantai ISA: SAP → ERP & CRM Platform → Enterprise Systems → Business & Management |
| R2 Teknologi implisit | ✓ | SAP berada di bawah domain Enterprise Systems yang dibutuhkan IT Consultant (SAP → ERP & CRM Platform → Enterprise Systems) DAN disebut bersama peran ini di 2 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | SAP tidak masuk 10 pelengkap teratas IT Consultant: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `WEB-2351-T` (webdev_linkedin, tambahan): “Application Configuration, Business Engagement, Communication, Financial Systems, Fitting, Problem Solving, Project Delivery, **SAP** Products, Spoken English, and Statutory Accounting Principles (SAP)”

**R3 skill inti: Analisis Data** (`rsbp explain --role "IT Consultant" --entity "Analisis Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Analisis Data adalah bagian (PART_OF) dari domain Data Analytics; rantainya: Analisis Data → Data Analytics → Data & AI |
| R3 Skill inti | ✓ | Analisis Data muncul di 36 dari 246 entri IT Consultant (14,6%), memenuhi ambang frekuensi ≥ 5 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Analisis Data sudah menjadi kebutuhan kuat IT Consultant (frekuensi 36), jadi bukan pelengkap. |

- `JST-81434816-S06` (jobstreet, tambahan): “visit us at https://www.softwareone.com/en the role we are seeking a highly skilled and experienced&nbsp;solution architect – **data analytics** &amp;”
- `JST-81434816-S07` (jobstreet, tambahan): “ai&nbsp;to join our team and play a crucial role in designing and implementing **data analytics** &amp;”

**R4 pelengkap: Amazon Redshift** (`rsbp explain --role "IT Consultant" --entity "Amazon Redshift" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Amazon Redshift diwarisi ke domain lewat rantai ISA: Amazon Redshift → Big Data & Pipeline Tool → Data Engineering → Data & AI |
| R2 Teknologi implisit | ✗ | Amazon Redshift tidak berada di bawah domain yang dibutuhkan IT Consultant (Business Analysis, Enterprise Systems), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | Amazon Redshift berasosiasi kuat dengan kebutuhan kuat IT Consultant (Snowflake, AWS, Data Warehousing, Microsoft Azure, ETL & Pipeline Data): jumlah NPMI 5 pemicu terkuat itu 2,7 (dari 8 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `JST-81434816-S11` (jobstreet, tambahan): “cloud expertise:leverage your extensive knowledge of aws / azure services such as amazon **redshift**, amazon emr, amazon kinesis, aws glue, azure ml, cognitive services, spark, data lake, azure synapse, fabric, openai, etc&nbsp;and others to architect robust data analytics platforms.”
- `JST-81434816-S20` (jobstreet, tambahan): “extensive hands-on experience with aws / azure services such as&nbsp;amazon **redshift**, amazon emr, amazon kinesis, aws glue or aws quick sight, aws bedrock,&nbsp;azure ml, cognitive services, spark, data lake, azure synapse, fabric, power bi, openai, and other platform like snowflake &amp;”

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
| R4 Skill pelengkap | ✗ | Odoo tidak masuk 10 pelengkap teratas IT Consultant: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Odoo pada entri IT Consultant; justifikasinya rantai dan angka.

## 5. Gambar jalur penjelasan (Neo4j)

Peran terbesar irisan ini, **Software Engineer**, dengan kueri `graf_penjelasan_*` dari `cypher/50-penjelasan.cypher`
(parameter sama dengan tabel di atas). Tabel pendamping tiap gambar ada di berkas `.csv` dengan nama sama.

![Software Engineer · JavaScript (teknologi)](../gambar/irisan/software-engineer-teknologi.png)

![Software Engineer · Pengembangan Perangkat Lunak (skill)](../gambar/irisan/software-engineer-skill.png)

![Software Engineer · Bootstrap (pelengkap)](../gambar/irisan/software-engineer-pelengkap.png)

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

Kesimpulan positif tanpa kalimat bukti non-test (justifikasinya hanya angka/rantai): QA Engineer · Troubleshooting; ERP Developer · jQuery.


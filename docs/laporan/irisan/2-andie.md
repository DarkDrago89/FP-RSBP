# Irisan Web & Desain (Andie): inferencing dan explanation

Peran: Backend Developer, Frontend Developer, Full Stack Developer, Web Developer, UI/UX Designer. Domain milik: Backend, Frontend, UI/UX Design. Aturan milik: R1 Pewarisan domain.
Dibangkitkan oleh `scripts/kerja_irisan.py` dari kamus beku v2 (impor Neo4j `75bd87253a232b1d`).
Aturan dihitung dengan cermin Python yang identik dengan Neo4j (`rsbp infer`: 113/113, 0 beda).

## 1. Semua aturan untuk peran irisan

| Peran | Entri | Skill inti (frekuensi) | Teknologi eksplisit teratas (bukti) | Eksplisit / kandidat | Pelengkap teratas (NPMI) |
|---|---:|---|---|:---:|---|
| Backend Developer | 960 | Pengembangan Perangkat Lunak (160), Pengembangan Backend (154), Komunikasi (59), Pemrograman Berorientasi Objek (55), Manajemen Basis Data (50) | Java (130), .NET (88), JavaScript (87), SQL (86), PHP (78) | 63 / 26 | jQuery (2,5), MongoDB (2,4), Hibernate (2,3), Bootstrap (2,2), CodeIgniter (2,2) |
| Frontend Developer | 504 | Pengembangan Frontend (95), Perancangan UI/UX (41), Pemrograman Web (36), Pengembangan Perangkat Lunak (36), Desain Responsif (26) | JavaScript (126), React (116), HTML (114), CSS (113), Angular (43) | 32 / 23 | Laravel (2,4), AJAX (2,3), Firebase (2,3), CodeIgniter (2,3), Pengembangan Full Stack (2,1) |
| Full Stack Developer | 422 | Pengembangan Perangkat Lunak (71), Pengembangan Frontend (62), Pengembangan Backend (58), Komunikasi (40), Pengembangan Full Stack (40), Pemrograman Web (25) | HTML (52), CSS (46), React (42), MySQL (41), Laravel (33) | 46 / 36 | Bootstrap (2,5), CodeIgniter (2,4), Hibernate (2,3), AJAX (2,2), Sass (2,2) |
| Web Developer | 337 | Pemrograman Web (62), Pengembangan Perangkat Lunak (32), Pengembangan Frontend (24), Perancangan UI/UX (23), Komunikasi (22), Kerja Sama Tim (21), Pengembangan Backend (19) | CSS (63), HTML (51), WordPress (30), Laravel (27), React (25) | 31 / 35 | Bootstrap (2,5), CodeIgniter (2,4), AJAX (2,2), Sass (2,2), MongoDB (2,2) |
| UI/UX Designer | 76 | Perancangan UI/UX (37), Kerja Sama Tim (7), Komunikasi (6) | Adobe Photoshop (22), Figma (13), Adobe Illustrator (11), Sketch (6), Adobe XD (4) | 6 / 2 | JavaScript (0,9), WordPress (0,8), HTML (0,8), CSS (0,8), Microsoft Office (0,7) |

## 2. Aturan milik irisan untuk semua peran: R1 Pewarisan domain

| Peran | Domain yang dibutuhkan | Teknologi yang mewarisi domain itu (ISA*) |
|---|---|---:|
| AI/ML Engineer | Machine Learning & AI, Programming Language | 52 |
| Backend Developer | Backend, Database, Programming Language | 89 |
| Business Analyst | Business Analysis, Project Management | 9 |
| Cloud Engineer | Cloud Computing, DevOps | 35 |
| Data Analyst | Data Analytics, Database | 36 |
| Data Annotator | Machine Learning & AI | 25 |
| Data Engineer | Cloud Computing, Data Engineering, Database | 49 |
| Data Scientist | Data Analytics, Machine Learning & AI | 45 |
| Database Administrator | Database | 16 |
| DevOps Engineer | Cloud Computing, DevOps | 35 |
| ERP Developer | Backend, Enterprise Systems | 53 |
| Frontend Developer | Frontend, Programming Language, UI/UX Design | 55 |
| Full Stack Developer | Backend, Database, Frontend | 82 |
| IT Consultant | Business Analysis, Enterprise Systems | 7 |
| IT Support Specialist | IT Support, Networking & System Administration | 19 |
| Mobile Developer | Mobile Development, Programming Language | 37 |
| Network & System Administrator | Networking & System Administration | 19 |
| Project Manager | Business Analysis, Project Management | 9 |
| QA Engineer | Quality Assurance | 17 |
| Security Engineer | Cybersecurity, Networking & System Administration | 28 |
| Software Engineer | Backend, Database, Programming Language | 89 |
| UI/UX Designer | UI/UX Design | 8 |
| Web Developer | Backend, Frontend | 66 |

## 3. Kesimpulan yang ditandai janggal

Pemeriksaan otomatis: peran kecil (< 60 entri), skill inti didominasi soft skill, pelengkap
berupa hub (degree centrality > 0,5), pelengkap dari satu pemicu, dan kandidat > 3× eksplisit.

- **UI/UX Designer**: Lebih dari separuh skill inti adalah soft skill (Kerja Sama Tim, Komunikasi).
- **UI/UX Designer**: Pelengkap lima besar yang berupa hub (degree centrality > 0,5): JavaScript, HTML, CSS.

Tinjauan manual:

- Efek AJAX (sudah diperbaiki): dengan jumlah lift, AJAX (21 entri) menjadi pelengkap nomor satu di Backend, Frontend, Full Stack, dan Web Developer karena daftar tag panjang menghitung entri yang sama untuk 19 pemicu. Dengan NPMI lima pemicu terkuat AJAX turun ke #2 (Frontend), #3 (Web), #4 (Full Stack), dan #8 (Backend); tetap ada karena memang relevan untuk pengembangan web.
- UI/UX Designer: JavaScript, HTML, CSS, WordPress, dan Microsoft Office lemah sebagai pelengkap desainer; Canva yang relevan ada di peringkat 6. Penyebabnya co-occurrence dihitung untuk seluruh korpus (batasan desain R4).
- Frontend Developer: Perancangan UI/UX sebagai skill inti (41 entri) wajar.
- R1: semua teknologi multi-induk mewarisi setiap leluhurnya, dan kasus negatif lolos (T33–T39).

## 4. Penjelasan per peran

Untuk setiap peran: ringkasan (R5 penetapan peran) dan penjelasan beberapa entitas dengan aturan
berbeda, termasuk kesimpulan negatif (mengapa *bukan*). Kalimat split test tidak ditampilkan.

### Backend Developer

`rsbp explain --role "Backend Developer" --teks` · 960 entri ditetapkan ke Backend Developer: 881 dari judul lowongan, 69 dari domain dominan dari entitas yang ditemukan, 10 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Java** (`rsbp explain --role "Backend Developer" --entity "Java" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Java diwarisi ke domain lewat rantai ISA: Java → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | Java berada di bawah domain Programming Language yang dibutuhkan Backend Developer (Java → Programming Language) DAN disebut bersama peran ini di 130 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Java sudah menjadi kebutuhan kuat Backend Developer (frekuensi 130), jadi bukan pelengkap. |

- `MEN-S0197` (mendeley, primer): “Mengelola mengoptimalkan database serta sistem API atau **Java** (Springboot)”
- `MEN-S0667` (mendeley, primer): “Mengembangkan dan memelihara aplikasi berbasis **Java** (Native & Spring Framework).”

**R3 skill inti: Pengembangan Perangkat Lunak** (`rsbp explain --role "Backend Developer" --entity "Pengembangan Perangkat Lunak" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pengembangan Perangkat Lunak adalah bagian (PART_OF) dari domain Software Development; rantainya: Pengembangan Perangkat Lunak → Software Development |
| R3 Skill inti | ✓ | Pengembangan Perangkat Lunak muncul di 160 dari 960 entri Backend Developer (16,7%), memenuhi ambang frekuensi ≥ 26 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pengembangan Perangkat Lunak sudah menjadi kebutuhan kuat Backend Developer (frekuensi 160), jadi bukan pelengkap. |

- `MEN-S0158` (mendeley, primer): “Membangun **mengembangkan aplikasi** menggunakan Laravel”
- `MEN-S0196` (mendeley, primer): “**Mengembangkan sistem** back end menggunakan Nodejs (NestJS)”

**R4 pelengkap: jQuery** (`rsbp explain --role "Backend Developer" --entity "jQuery" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | jQuery diwarisi ke domain lewat rantai ISA: jQuery → Frontend Framework → Frontend → Software Development |
| R2 Teknologi implisit | ✗ | jQuery tidak berada di bawah domain yang dibutuhkan Backend Developer (Backend, Database, Programming Language), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | jQuery berasosiasi kuat dengan kebutuhan kuat Backend Developer (CSS, JavaScript, HTML, PHP, Laravel): jumlah NPMI 5 pemicu terkuat itu 2,5 (dari 31 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0082-S01` (webdev_jobstreet, tambahan): “Minimum Bachelor's degree from Information Engineering (IT) Minimum 2 years work experience in 1 company as a Backend Developer Experienced and familiar with Web Programming: PH P, My SQL, Ajax, JavaScript/**j Query**, HTML, CSS Experienced and familiar with API/ REST API/ JSO N API/ Web Service Concept Have worked on projects with REST API which is an added value Mastering the PHP Framework (Code”
- `WEB-0216-S01` (webdev_jobstreet, tambahan): “Experience in HTML, CS S, PH P, Javascript, My SQL, and Git Experience in Programming Frameworks such as Laravel, **J Query**, Vue.js, Socket.”

**Negatif: mengapa bukan skill inti: Pemecahan Masalah** (`rsbp explain --role "Backend Developer" --entity "Pemecahan Masalah" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pemecahan Masalah adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Pemecahan Masalah → Professional Skills |
| R3 Skill inti | ✗ | Pemecahan Masalah bukan skill inti Backend Developer: proporsi 4,5% < 5,0%. |
| R4 Skill pelengkap | ✗ | Pemecahan Masalah sudah menjadi kebutuhan kuat Backend Developer (frekuensi 43), jadi bukan pelengkap. |

- `WEB-0059-S01` (webdev_jobstreet, tambahan): “Proven work experience as a Back-end developer In-depth understanding of the entire web development process (design, development and deployment) Working knowledge of Laravel framework, no SQL Database Familiarity with front-end languages ​​(e.g. HTML, JavaScript and CS S) Excellent analytical and time management skills Teamwork skills with a **problem-solving** attitude Familiar Git Flow”
- `WEB-0074-S08` (webdev_jobstreet, tambahan): “Strong analytical skills, **problem-solving** aptitude, and attention to details.”

**Negatif: kandidat, bukan kebutuhan pasti: Dart** (`rsbp explain --role "Backend Developer" --entity "Dart" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Dart diwarisi ke domain lewat rantai ISA: Dart → Mobile Development → Software Development; Dart → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | Dart hanya disimpulkan dari taksonomi (Dart → Programming Language): domainnya dibutuhkan Backend Developer, tetapi Dart tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Dart tidak masuk 10 pelengkap teratas Backend Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Dart pada entri Backend Developer; justifikasinya rantai dan angka.

### Frontend Developer

`rsbp explain --role "Frontend Developer" --teks` · 504 entri ditetapkan ke Frontend Developer: 437 dari judul lowongan, 64 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: JavaScript** (`rsbp explain --role "Frontend Developer" --entity "JavaScript" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | JavaScript diwarisi ke domain lewat rantai ISA: JavaScript → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | JavaScript berada di bawah domain Programming Language yang dibutuhkan Frontend Developer (JavaScript → Programming Language) DAN disebut bersama peran ini di 126 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | JavaScript sudah menjadi kebutuhan kuat Frontend Developer (frekuensi 126), jadi bukan pelengkap. |

- `MEN-S0684` (mendeley, primer): “Familiar dengan CMS WordPress lebih disukai, HTML, CSS, dan dasar-dasar **JavaScript** atau PHP.”
- `MEN-S0734` (mendeley, primer): “mengimplementasikan HTML, CSS, **JavaScript**/TypeScript.”

**R3 skill inti: Pengembangan Frontend** (`rsbp explain --role "Frontend Developer" --entity "Pengembangan Frontend" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pengembangan Frontend adalah bagian (PART_OF) dari domain Frontend; rantainya: Pengembangan Frontend → Frontend → Software Development |
| R3 Skill inti | ✓ | Pengembangan Frontend muncul di 95 dari 504 entri Frontend Developer (18,8%), memenuhi ambang frekuensi ≥ 9 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pengembangan Frontend sudah menjadi kebutuhan kuat Frontend Developer (frekuensi 95), jadi bukan pelengkap. |

- `MEN-S0028` (mendeley, primer): “Berkolaborasi dengan tim **frontend** tim lainnya untuk memastikan sistem berjalan optimal”
- `MEN-S0042` (mendeley, primer): “Berkolaborasi dengan **front end** stakeholders untuk menerapkan requirements dan me-deliver solusi.”

**R4 pelengkap: Laravel** (`rsbp explain --role "Frontend Developer" --entity "Laravel" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Laravel diwarisi ke domain lewat rantai ISA: Laravel → Backend Framework → Backend → Software Development |
| R2 Teknologi implisit | ✗ | Laravel tidak berada di bawah domain yang dibutuhkan Frontend Developer (Frontend, Programming Language, UI/UX Design), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | Laravel berasosiasi kuat dengan kebutuhan kuat Frontend Developer (PHP, Node.js, MySQL, CSS, jQuery): jumlah NPMI 5 pemicu terkuat itu 2,4 (dari 31 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0429-S01` (webdev_jobstreet, tambahan): “Bachelor's degree in Software Engineering, or a related subject is required Candidates must have experience developing websites using modern framework React.js (preferred) or Vue.js or Angular Knowledge of asynchronous request handling, partial page updates and AJAX Understanding of web markup, including HTML5, CSS3 Understanding of cross-browser compatibility issues and ways to work around them H”
- `WEB-0570-S06` (webdev_jobstreet, tambahan): “Understanding C++, CS S, Javascript, HTML, MYSQL, PH P, **Laravel** programming”

**Negatif: mengapa bukan skill inti: Kerja Sama Tim** (`rsbp explain --role "Frontend Developer" --entity "Kerja Sama Tim" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Kerja Sama Tim adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Kerja Sama Tim → Professional Skills |
| R3 Skill inti | ✗ | Kerja Sama Tim bukan skill inti Frontend Developer: proporsi 4,8% < 5,0%. |
| R4 Skill pelengkap | ✗ | Kerja Sama Tim sudah menjadi kebutuhan kuat Frontend Developer (frekuensi 24), jadi bukan pelengkap. |

- `MEN-S0028` (mendeley, primer): “**Berkolaborasi** dengan tim frontend tim lainnya untuk memastikan sistem berjalan optimal”
- `MEN-S0042` (mendeley, primer): “**Berkolaborasi** dengan front end stakeholders untuk menerapkan requirements dan me-deliver solusi.”

**Negatif: kandidat, bukan kebutuhan pasti: Go** (`rsbp explain --role "Frontend Developer" --entity "Go" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Go diwarisi ke domain lewat rantai ISA: Go → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | Go hanya disimpulkan dari taksonomi (Go → Programming Language): domainnya dibutuhkan Frontend Developer, tetapi Go tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Go tidak masuk 10 pelengkap teratas Frontend Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Go pada entri Frontend Developer; justifikasinya rantai dan angka.

### Full Stack Developer

`rsbp explain --role "Full Stack Developer" --teks` · 422 entri ditetapkan ke Full Stack Developer: 420 dari judul lowongan, 2 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: HTML** (`rsbp explain --role "Full Stack Developer" --entity "HTML" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | HTML diwarisi ke domain lewat rantai ISA: HTML → Web Markup & Styling → Frontend → Software Development |
| R2 Teknologi implisit | ✓ | HTML berada di bawah domain Frontend yang dibutuhkan Full Stack Developer (HTML → Web Markup & Styling → Frontend) DAN disebut bersama peran ini di 52 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | HTML sudah menjadi kebutuhan kuat Full Stack Developer (frekuensi 52), jadi bukan pelengkap. |

- `WEB-0027-S03` (webdev_jobstreet, tambahan): “Have basic front-end development experience, understand **HTML**, CS S, Javascript;”
- `WEB-0105-S03` (webdev_jobstreet, tambahan): “Mastering **HTML**, CS, Javascript, Web programming (Ruby, framework).”

**R3 skill inti: Pengembangan Perangkat Lunak** (`rsbp explain --role "Full Stack Developer" --entity "Pengembangan Perangkat Lunak" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pengembangan Perangkat Lunak adalah bagian (PART_OF) dari domain Software Development; rantainya: Pengembangan Perangkat Lunak → Software Development |
| R3 Skill inti | ✓ | Pengembangan Perangkat Lunak muncul di 71 dari 422 entri Full Stack Developer (16,8%), memenuhi ambang frekuensi ≥ 9 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pengembangan Perangkat Lunak sudah menjadi kebutuhan kuat Full Stack Developer (frekuensi 71), jadi bukan pelengkap. |

- `WEB-0004-S02` (webdev_jobstreet, tambahan): “3 - 8 years **software development** experience in which minimum 2 years in full stack experience (Web- Mobile and Frontend- Backend).”
- `WEB-0013-S04` (webdev_jobstreet, tambahan): “Familiarity with OO P design principles and or functional **programming**.”

**R4 pelengkap: Bootstrap** (`rsbp explain --role "Full Stack Developer" --entity "Bootstrap" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Bootstrap diwarisi ke domain lewat rantai ISA: Bootstrap → Web Markup & Styling → Frontend → Software Development |
| R2 Teknologi implisit | ✓ | Bootstrap berada di bawah domain Frontend yang dibutuhkan Full Stack Developer (Bootstrap → Web Markup & Styling → Frontend) DAN disebut bersama peran ini di 7 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Bootstrap berasosiasi kuat dengan kebutuhan kuat Full Stack Developer (jQuery, CSS, JavaScript, HTML, REST API): jumlah NPMI 5 pemicu terkuat itu 2,5 (dari 27 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0126-S02` (webdev_jobstreet, tambahan): “Basic understanding of front-end technologies and platforms, such as React J S, HTML5, CSS3, JavaScript, j Query and **Bootstrap**.”
- `WEB-0377-S01` (webdev_jobstreet, tambahan): “Able to communicate online effectively and efficiently High discipline according to schedule Skills as a full stack developer, namely good at frontend/design, as well as backend/coding Mastering PHP, PYTHON, HTML, **Bootstrap**, CS S, Javascript, Jquery, My SQL programming , Photoshop, Corel Draw Understand Git/Github, Bitbucked, plus factors Already have a large portfolio in creating websites and”

**Negatif: mengapa bukan skill inti: Pemrograman Berorientasi Objek** (`rsbp explain --role "Full Stack Developer" --entity "Pemrograman Berorientasi Objek" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pemrograman Berorientasi Objek adalah bagian (PART_OF) dari domain Programming Language; rantainya: Pemrograman Berorientasi Objek → Programming Language → Software Development |
| R3 Skill inti | ✗ | Pemrograman Berorientasi Objek bukan skill inti Full Stack Developer: proporsi 5,0% < 5,0%. |
| R4 Skill pelengkap | ✗ | Pemrograman Berorientasi Objek sudah menjadi kebutuhan kuat Full Stack Developer (frekuensi 21), jadi bukan pelengkap. |

- `WEB-0013-S04` (webdev_jobstreet, tambahan): “Familiarity with **OO P** design principles and or functional programming.”
- `WEB-0027-S01` (webdev_jobstreet, tambahan): “Minimum S1 Computer Science/Informatics Engineering/Information Systems/Information Systems Experience as Full Stack Software Development minimum 3 years Have good **object-oriented** design methods and programming ideas, and have PH P project experience;”

**Negatif: kandidat, bukan kebutuhan pasti: Kafka** (`rsbp explain --role "Full Stack Developer" --entity "Kafka" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Kafka diwarisi ke domain lewat rantai ISA: Kafka → Message Broker → Backend → Software Development |
| R2 Teknologi implisit | ✓ | Kafka hanya disimpulkan dari taksonomi (Kafka → Message Broker → Backend): domainnya dibutuhkan Full Stack Developer, tetapi Kafka tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Kafka tidak masuk 10 pelengkap teratas Full Stack Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Kafka pada entri Full Stack Developer; justifikasinya rantai dan angka.

### Web Developer

`rsbp explain --role "Web Developer" --teks` · 337 entri ditetapkan ke Web Developer: 335 dari judul lowongan, 2 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: CSS** (`rsbp explain --role "Web Developer" --entity "CSS" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | CSS diwarisi ke domain lewat rantai ISA: CSS → Web Markup & Styling → Frontend → Software Development |
| R2 Teknologi implisit | ✓ | CSS berada di bawah domain Frontend yang dibutuhkan Web Developer (CSS → Web Markup & Styling → Frontend) DAN disebut bersama peran ini di 63 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | CSS sudah menjadi kebutuhan kuat Web Developer (frekuensi 63), jadi bukan pelengkap. |

- `WEB-0006-S01` (webdev_jobstreet, tambahan): “PH P/ My SQL, Javascript, CM S, Code Igniter/ Laravel, Open Cart, XM L, XHTML, **CS S**, API integration, Payment Gateways, XM L.”
- `WEB-0018-S01` (webdev_jobstreet, tambahan): “Mastering the programming languages ​​HTML5, **CSS3**, Server-side CS S, Pre processing platform, SAS S, Java Script with responsive design, React JS Mastering the use of Node J S, React J S, .”

**R3 skill inti: Pemrograman Web** (`rsbp explain --role "Web Developer" --entity "Pemrograman Web" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pemrograman Web adalah bagian (PART_OF) dari domain Software Development; rantainya: Pemrograman Web → Software Development |
| R3 Skill inti | ✓ | Pemrograman Web muncul di 62 dari 337 entri Web Developer (18,4%), memenuhi ambang frekuensi ≥ 8 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Pemrograman Web sudah menjadi kebutuhan kuat Web Developer (frekuensi 62), jadi bukan pelengkap. |

- `WEB-0012-S08` (webdev_jobstreet, tambahan): “Collaborate with UI / UX / Designer regarding improvements to **web applications** / web programs.”
- `WEB-0036-S07` (webdev_jobstreet, tambahan): “Preferably candidates with 1-2 years of working experience in the **web development** field.”

**R4 pelengkap: Bootstrap** (`rsbp explain --role "Web Developer" --entity "Bootstrap" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Bootstrap diwarisi ke domain lewat rantai ISA: Bootstrap → Web Markup & Styling → Frontend → Software Development |
| R2 Teknologi implisit | ✓ | Bootstrap berada di bawah domain Frontend yang dibutuhkan Web Developer (Bootstrap → Web Markup & Styling → Frontend) DAN disebut bersama peran ini di 6 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Bootstrap berasosiasi kuat dengan kebutuhan kuat Web Developer (jQuery, CSS, JavaScript, HTML, REST API): jumlah NPMI 5 pemicu terkuat itu 2,5 (dari 29 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-0016-S02` (webdev_jobstreet, tambahan): “Minimum of 1 year of experience in program/software/system development Familiar with PHP, Javascript, HTML, and **Bootstrap** Having a good knowledge of REST API Proficiency in converting a design to web interface and has good design sense.”
- `WEB-1677-T` (webdev_glints, tambahan): “JavaScript HTML5 **Bootstrap** CSS3 Elementor PHP REST API WordPress Development”

**Negatif: mengapa bukan skill inti: Pemecahan Masalah** (`rsbp explain --role "Web Developer" --entity "Pemecahan Masalah" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Pemecahan Masalah adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Pemecahan Masalah → Professional Skills |
| R3 Skill inti | ✗ | Pemecahan Masalah bukan skill inti Web Developer: proporsi 4,5% < 5,0%. |
| R4 Skill pelengkap | ✗ | Pemecahan Masalah sudah menjadi kebutuhan kuat Web Developer (frekuensi 15), jadi bukan pelengkap. |

- `WEB-0092-S02` (webdev_jobstreet, tambahan): “NE T, Javascript, etc Familiar and comfortable with the use of CM S such as Drupal and/or WordPress A solid understanding of how web applications work including security, session management, and best development practices Adequate knowledge of relational database systems, Object Oriented Programming and web application development Aggressive problem diagnosis and creative **problem solving skills]”
- `WEB-0153-S02` (webdev_jobstreet, tambahan): “Proven experience as a full-stack web developer Aggressive problem diagnosis and creative **problem-solving** skills.”

**Negatif: kandidat, bukan kebutuhan pasti: Redux** (`rsbp explain --role "Web Developer" --entity "Redux" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Redux diwarisi ke domain lewat rantai ISA: Redux → Frontend Framework → Frontend → Software Development |
| R2 Teknologi implisit | ✓ | Redux hanya disimpulkan dari taksonomi (Redux → Frontend Framework → Frontend): domainnya dibutuhkan Web Developer, tetapi Redux tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Redux tidak masuk 10 pelengkap teratas Web Developer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Redux pada entri Web Developer; justifikasinya rantai dan angka.

### UI/UX Designer

`rsbp explain --role "UI/UX Designer" --teks` · 76 entri ditetapkan ke UI/UX Designer: 44 dari judul lowongan, 30 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Adobe Photoshop** (`rsbp explain --role "UI/UX Designer" --entity "Adobe Photoshop" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Adobe Photoshop diwarisi ke domain lewat rantai ISA: Adobe Photoshop → Design Tool → UI/UX Design → Design |
| R2 Teknologi implisit | ✓ | Adobe Photoshop berada di bawah domain UI/UX Design yang dibutuhkan UI/UX Designer (Adobe Photoshop → Design Tool → UI/UX Design) DAN disebut bersama peran ini di 22 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Adobe Photoshop sudah menjadi kebutuhan kuat UI/UX Designer (frekuensi 22), jadi bukan pelengkap. |

- `WEB-0501-S01` (webdev_jobstreet, tambahan): “Mastering **Adobe Photoshop**.”
- `WEB-0627-S01` (webdev_jobstreet, tambahan): “Proficient in Graphic Design using softwares (**Adobe Photoshop**, Canva, etc.).”

**R3 skill inti: Perancangan UI/UX** (`rsbp explain --role "UI/UX Designer" --entity "Perancangan UI/UX" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Perancangan UI/UX adalah bagian (PART_OF) dari domain UI/UX Design; rantainya: Perancangan UI/UX → UI/UX Design → Design |
| R3 Skill inti | ✓ | Perancangan UI/UX muncul di 37 dari 76 entri UI/UX Designer (48,7%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Perancangan UI/UX sudah menjadi kebutuhan kuat UI/UX Designer (frekuensi 37), jadi bukan pelengkap. |

- `MEN-S0051` (mendeley, primer): “Membangun merancang tampilan **antarmuka** pengguna”
- `MEN-S0071` (mendeley, primer): “Membuat mengubah desain **tampilan website** agar menarik profesional”

**R4 pelengkap: JavaScript** (`rsbp explain --role "UI/UX Designer" --entity "JavaScript" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | JavaScript diwarisi ke domain lewat rantai ISA: JavaScript → Programming Language → Software Development |
| R2 Teknologi implisit | ✗ | JavaScript tidak berada di bawah domain yang dibutuhkan UI/UX Designer (UI/UX Design), jadi tidak disimpulkan sebagai teknologi peran ini. |
| R4 Skill pelengkap | ✓ | JavaScript berasosiasi kuat dengan kebutuhan kuat UI/UX Designer (Sketch, Perancangan UI/UX, Adobe Photoshop, Komunikasi, Figma): jumlah NPMI 5 pemicu terkuat itu 0,9 (dari 6 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-1000-T` (webdev_techinasia, tambahan): “ui ux design sketch html css **javascript** adobe photoshop illustrator”
- `WEB-1235-T` (webdev_glints, tambahan): “In Vision Figma Sketch Adobe Photoshop **JavaScript**”

**Negatif: mengapa bukan skill inti: Analisis Kebutuhan** (`rsbp explain --role "UI/UX Designer" --entity "Analisis Kebutuhan" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Analisis Kebutuhan adalah bagian (PART_OF) dari domain Business Analysis; rantainya: Analisis Kebutuhan → Business Analysis → Business & Management |
| R3 Skill inti | ✗ | Analisis Kebutuhan bukan skill inti UI/UX Designer: frekuensi 2 < 3 dan proporsi 2,6% < 5,0%. |
| R4 Skill pelengkap | ✗ | Analisis Kebutuhan tidak masuk 10 pelengkap teratas UI/UX Designer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- `WEB-0450-S01` (webdev_jobstreet, tambahan): “Meeting with users to gather **user requirements** and needs.”
- `WEB-0558-S01` (webdev_jobstreet, tambahan): “Qualifications : Creating user Centrix designs by understanding **business requirements**, and user feedback Creating user flows, wireframes, prototypes and mock-ups Translating requirements into style guides, design systems, design patterns and attractive user interfaces Designing UI elements such as input controls, navigational components and informational components, Icon & typographic Identify”

**Negatif: kandidat, bukan kebutuhan pasti: InVision** (`rsbp explain --role "UI/UX Designer" --entity "InVision" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | InVision diwarisi ke domain lewat rantai ISA: InVision → Design Tool → UI/UX Design → Design |
| R2 Teknologi implisit | ✓ | InVision hanya disimpulkan dari taksonomi (InVision → Design Tool → UI/UX Design): domainnya dibutuhkan UI/UX Designer, tetapi InVision tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | InVision tidak masuk 10 pelengkap teratas UI/UX Designer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut InVision pada entri UI/UX Designer; justifikasinya rantai dan angka.

## 5. Gambar jalur penjelasan (Neo4j)

Peran terbesar irisan ini, **Backend Developer**, dengan kueri `graf_penjelasan_*` dari `cypher/50-penjelasan.cypher`
(parameter sama dengan tabel di atas). Tabel pendamping tiap gambar ada di berkas `.csv` dengan nama sama.

![Backend Developer · Java (teknologi)](../gambar/irisan/backend-developer-teknologi.png)

![Backend Developer · Pengembangan Perangkat Lunak (skill)](../gambar/irisan/backend-developer-skill.png)

![Backend Developer · jQuery (pelengkap)](../gambar/irisan/backend-developer-pelengkap.png)

## 6. Posisi entitas irisan di jaringan (centrality dan komunitas)

80 dari 354 entitas jaringan berada di domain milik irisan ini. Sebaran komunitasnya:
komunitas 2: 55, komunitas 0: 18, komunitas 1: 3, komunitas 3: 3, komunitas 5: 1.

| Entitas | Label | Frekuensi | Degree centrality | Betweenness | PageRank | Komunitas |
|---|---|---:|---:|---:|---:|---:|
| CSS | Technology | 376 | 0,527 | 0,0180 | 0,0207 | 2 |
| HTML | Technology | 370 | 0,527 | 0,0181 | 0,0199 | 2 |
| Pengembangan Backend | Skill | 312 | 0,448 | 0,0090 | 0,0124 | 2 |
| React | Technology | 263 | 0,402 | 0,0060 | 0,0116 | 2 |
| Pengembangan Frontend | Skill | 253 | 0,402 | 0,0052 | 0,0101 | 2 |
| REST API | Technology | 171 | 0,439 | 0,0089 | 0,0089 | 2 |
| Laravel | Technology | 160 | 0,360 | 0,0032 | 0,0079 | 2 |
| Node.js | Technology | 135 | 0,385 | 0,0049 | 0,0076 | 2 |
| .NET | Technology | 190 | 0,357 | 0,0037 | 0,0069 | 0 |
| Angular | Technology | 110 | 0,348 | 0,0044 | 0,0063 | 2 |

Tafsir: entitas irisan paling banyak berada di komunitas 2 (55 dari 80). Entitas dengan PageRank tertinggi adalah CSS; entitas dengan betweenness tinggi menjadi jembatan ke komunitas lain, sedangkan entitas berfrekuensi tinggi tetapi berbetweenness rendah adalah kebutuhan inti yang terkumpul di satu komunitas.


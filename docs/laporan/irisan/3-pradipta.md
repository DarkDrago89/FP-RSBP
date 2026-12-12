# Irisan Data Engineering & AI (Pradipta): inferencing dan explanation

Peran: Data Engineer, Data Scientist, AI/ML Engineer, Database Administrator. Domain milik: Data Engineering, Machine Learning & AI, Database. Aturan milik: R5 Penetapan JobRole.
Dibangkitkan oleh `scripts/kerja_irisan.py` dari kamus beku v2 (impor Neo4j `75bd87253a232b1d`).
Aturan dihitung dengan cermin Python yang identik dengan Neo4j (`rsbp infer`: 113/113, 0 beda).

## 1. Semua aturan untuk peran irisan

| Peran | Entri | Skill inti (frekuensi) | Teknologi eksplisit teratas (bukti) | Eksplisit / kandidat | Pelengkap teratas (NPMI) |
|---|---:|---|---|:---:|---|
| Data Engineer | 1002 | ETL & Pipeline Data (163), Analisis Data (93), Rekayasa Data (81), Data Warehousing (72), Kerja Sama Tim (68), Perancangan Basis Data (60) | SQL (89), AWS (39), Apache Spark (33), Google Cloud Platform (31), Hadoop (29) | 38 / 11 | Amazon Redshift (2,9), Apache Hive (2,8), Kafka (2,5), Power BI (2,4), dbt (2,4) |
| Data Scientist | 791 | Analisis Data (116), Sains Data (86), Statistika (74), Machine Learning (69), Komunikasi (49), Kecerdasan Buatan (41) | Power BI (17), Tableau (15), Scikit-learn (12), TensorFlow (11), PyTorch (11) | 19 / 26 | Microsoft Excel (2,3), Matplotlib (2,3), Looker Studio (2,1), Looker (2,1), SAS (2,1) |
| AI/ML Engineer | 616 | Kecerdasan Buatan (230), Machine Learning (116), Kerja Sama Tim (52), Computer Vision (50), Deployment Aplikasi (42), Generative AI (34), Komunikasi (33), Analisis Data (31) | Python (46), PyTorch (31), TensorFlow (30), Scikit-learn (18), Keras (11) | 30 / 22 | Keras (2,8), OpenAI API (1,9), Apache Spark (1,9), Hadoop (1,9), R (1,9) |
| Database Administrator | 54 | Manajemen Basis Data (26), Perancangan Basis Data (5), Basis Data NoSQL (4) | SQL (16), MySQL (15), PostgreSQL (13), Microsoft SQL Server (9), Oracle Database (5) | 8 / 8 | Optimasi Query (1,8), Redis (1,8), Jenkins (1,8), Basis Data Relasional (1,8), Node.js (1,7) |

## 2. Aturan milik irisan untuk semua peran: R5 Penetapan JobRole

| Peran | Entri | Judul | Sebutan di kalimat | Domain dominan |
|---|---:|---:|---:|---:|
| AI/ML Engineer | 616 | 517 | 1 | 98 |
| Backend Developer | 960 | 881 | 10 | 69 |
| Business Analyst | 75 | 54 | 2 | 19 |
| Cloud Engineer | 17 | 13 | 0 | 4 |
| Data Analyst | 1812 | 1704 | 2 | 106 |
| Data Annotator | 16 | 16 | 0 | 0 |
| Data Engineer | 1002 | 980 | 2 | 20 |
| Data Scientist | 791 | 788 | 3 | 0 |
| Database Administrator | 54 | 10 | 1 | 43 |
| DevOps Engineer | 56 | 23 | 0 | 33 |
| ERP Developer | 171 | 162 | 0 | 9 |
| Frontend Developer | 504 | 437 | 3 | 64 |
| Full Stack Developer | 422 | 420 | 2 | 0 |
| IT Consultant | 246 | 246 | 0 | 0 |
| IT Support Specialist | 84 | 3 | 7 | 74 |
| Mobile Developer | 401 | 380 | 3 | 18 |
| Network & System Administrator | 66 | 28 | 0 | 38 |
| Project Manager | 68 | 53 | 3 | 12 |
| QA Engineer | 51 | 26 | 1 | 24 |
| Security Engineer | 59 | 39 | 0 | 20 |
| Software Engineer | 912 | 887 | 25 | 0 |
| UI/UX Designer | 76 | 44 | 2 | 30 |
| Web Developer | 337 | 335 | 2 | 0 |
| Unknown | 914 | – | – | – |

## 3. Kesimpulan yang ditandai janggal

Pemeriksaan otomatis: peran kecil (< 60 entri), skill inti didominasi soft skill, pelengkap
berupa hub (degree centrality > 0,5), pelengkap dari satu pemicu, dan kandidat > 3× eksplisit.

- **Database Administrator**: Hanya 54 entri; skill inti dan pelengkap bisa berubah oleh beberapa lowongan.

Tinjauan manual:

- Pelengkap Data Engineer (Redshift, Hive, Kafka, Power BI, dbt) dan AI/ML Engineer (Keras, OpenAI API, Spark, Hadoop, R) sesuai peran.
- Database Administrator: Redis dan Jenkins sebagai pelengkap lemah (dengan jumlah lift: Struts dan Jenkins). Peran ini hanya 54 entri, sehingga beberapa lowongan dengan daftar tag panjang bisa mendominasi.
- Data Scientist: pelengkap Microsoft Excel, Looker Studio, Looker, dan SAS menunjukkan tumpang tindih dengan Data Analyst.
- R5: 116 dari 119 perubahan peran berasal dari pola judul baru; tidak ada entri split test yang berubah peran.

## 4. Penjelasan per peran

Untuk setiap peran: ringkasan (R5 penetapan peran) dan penjelasan beberapa entitas dengan aturan
berbeda, termasuk kesimpulan negatif (mengapa *bukan*). Kalimat split test tidak ditampilkan.

### Data Engineer

`rsbp explain --role "Data Engineer" --teks` · 1002 entri ditetapkan ke Data Engineer: 980 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: SQL** (`rsbp explain --role "Data Engineer" --entity "SQL" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | SQL diwarisi ke domain lewat rantai ISA: SQL → Query Language → Database → Data & AI |
| R2 Teknologi implisit | ✓ | SQL berada di bawah domain Database yang dibutuhkan Data Engineer (SQL → Query Language → Database) DAN disebut bersama peran ini di 89 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | SQL sudah menjadi kebutuhan kuat Data Engineer (frekuensi 89), jadi bukan pelengkap. |

- `GLI-00577c1c-T` (glints, tambahan): “['Data Engineering', 'Hadoop', '**SQL**', 'Python']”
- `GLI-043caae8-T` (glints, tambahan): “['Phyton', 'ETL', 'spreadsheet', '**SQL**']”

**R3 skill inti: ETL & Pipeline Data** (`rsbp explain --role "Data Engineer" --entity "ETL & Pipeline Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | ETL & Pipeline Data adalah bagian (PART_OF) dari domain Data Engineering; rantainya: ETL & Pipeline Data → Data Engineering → Data & AI |
| R3 Skill inti | ✓ | ETL & Pipeline Data muncul di 163 dari 1002 entri Data Engineer (16,3%), memenuhi ambang frekuensi ≥ 20 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | ETL & Pipeline Data sudah menjadi kebutuhan kuat Data Engineer (frekuensi 163), jadi bukan pelengkap. |

- `MEN-S0599` (mendeley, primer): “Membangun **pipeline data** processing dan otomasi.”
- `GLI-043caae8-T` (glints, tambahan): “['Phyton', '**ETL**', 'spreadsheet', 'SQL']”

**R4 pelengkap: Amazon Redshift** (`rsbp explain --role "Data Engineer" --entity "Amazon Redshift" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Amazon Redshift diwarisi ke domain lewat rantai ISA: Amazon Redshift → Big Data & Pipeline Tool → Data Engineering → Data & AI |
| R2 Teknologi implisit | ✓ | Amazon Redshift berada di bawah domain Data Engineering yang dibutuhkan Data Engineer (Amazon Redshift → Big Data & Pipeline Tool → Data Engineering) DAN disebut bersama peran ini di 12 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Amazon Redshift berasosiasi kuat dengan kebutuhan kuat Data Engineer (Google BigQuery, AWS, Apache Spark, Data Warehousing, Apache Airflow): jumlah NPMI 5 pemicu terkuat itu 2,9 (dari 13 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `GLI-113e4226-T` (glints, tambahan): “['Qlik Sense', 'SQL', 'Aws **Redshift**', 'ETL', 'Data Modeling', 'Azura Synapse', 'Google BigQuery']”
- `GLI-eb1f3d5a-T` (glints, tambahan): “['Data Architecture', 'Performance optimization', 'Python', 'Data Pipeline Management', 'Apache Airflow', '**Redshift**', 'Cloud Integration', 'SQL', 'Documentation And Best Practices', 'snowflake', 'Data Quality Assurance', 'Data Engineering', 'Monitoring And Maintenance', 'Apache Spark', 'Google BigQuery']”

**Negatif: mengapa bukan skill inti: Komunikasi** (`rsbp explain --role "Data Engineer" --entity "Komunikasi" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Komunikasi adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Komunikasi → Professional Skills |
| R3 Skill inti | ✗ | Komunikasi bukan skill inti Data Engineer: proporsi 4,8% < 5,0%. |
| R4 Skill pelengkap | ✗ | Komunikasi sudah menjadi kebutuhan kuat Data Engineer (frekuensi 48), jadi bukan pelengkap. |

- `GLI-c7a9484d-T` (glints, tambahan): “['Teamwork', '**Communication Skills**', 'Warehouse Management', 'Warehouse Operator']”
- `JST-79661872-S05` (jobstreet, tambahan): “ensure data integrity and availability for various applications and **stakeholders**.”

**Negatif: kandidat, bukan kebutuhan pasti: Firebase** (`rsbp explain --role "Data Engineer" --entity "Firebase" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Firebase diwarisi ke domain lewat rantai ISA: Firebase → Cloud Platform → Cloud Computing → Infrastructure & Operations; Firebase → Mobile Development → Software Development |
| R2 Teknologi implisit | ✓ | Firebase hanya disimpulkan dari taksonomi (Firebase → Cloud Platform → Cloud Computing): domainnya dibutuhkan Data Engineer, tetapi Firebase tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Firebase tidak masuk 10 pelengkap teratas Data Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Firebase pada entri Data Engineer; justifikasinya rantai dan angka.

### Data Scientist

`rsbp explain --role "Data Scientist" --teks` · 791 entri ditetapkan ke Data Scientist: 788 dari judul lowongan, 3 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Power BI** (`rsbp explain --role "Data Scientist" --entity "Power BI" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Power BI diwarisi ke domain lewat rantai ISA: Power BI → BI & Visualization Tool → Data Analytics → Data & AI |
| R2 Teknologi implisit | ✓ | Power BI berada di bawah domain Data Analytics yang dibutuhkan Data Scientist (Power BI → BI & Visualization Tool → Data Analytics) DAN disebut bersama peran ini di 17 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Power BI sudah menjadi kebutuhan kuat Data Scientist (frekuensi 17), jadi bukan pelengkap. |

- `GLI-6122e53e-T` (glints, tambahan): “['Hadoop', 'R Programming', '**Power BI**', 'Python', 'Data Analytics', 'Oracle Database', 'Tableau', 'SQL', 'Machine Learning', 'NoSQL']”
- `GLI-c7add6f8-T` (glints, tambahan): “['**Power BI**', 'Python', 'Streamlit', 'Perform Eda', 'PyTorch', 'Titan', 'TensorFlow', 'Anthropic', 'Graph Neural Networks (gnns)', 'Scikit-learn', 'reinforcement learning', 'Cohere', 'Tableau', 'Microsoft Fabric']”

**R3 skill inti: Analisis Data** (`rsbp explain --role "Data Scientist" --entity "Analisis Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Analisis Data adalah bagian (PART_OF) dari domain Data Analytics; rantainya: Analisis Data → Data Analytics → Data & AI |
| R3 Skill inti | ✓ | Analisis Data muncul di 116 dari 791 entri Data Scientist (14,7%), memenuhi ambang frekuensi ≥ 14 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Analisis Data sudah menjadi kebutuhan kuat Data Scientist (frekuensi 116), jadi bukan pelengkap. |

- `GLI-3c65545d-T` (glints, tambahan): “['Machine Learning', 'SQL', 'Team Leadership', '**Data Analytics**', 'Python', 'SQL Query']”
- `GLI-5bb19da8-T` (glints, tambahan): “['Data Science', '**Data Analytics**', 'SQL', 'Machine Learning']”

**R4 pelengkap: Microsoft Excel** (`rsbp explain --role "Data Scientist" --entity "Microsoft Excel" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Microsoft Excel diwarisi ke domain lewat rantai ISA: Microsoft Excel → Spreadsheet Tool → Data Analytics → Data & AI |
| R2 Teknologi implisit | ✓ | Microsoft Excel berada di bawah domain Data Analytics yang dibutuhkan Data Scientist (Microsoft Excel → Spreadsheet Tool → Data Analytics) DAN disebut bersama peran ini di 5 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Microsoft Excel berasosiasi kuat dengan kebutuhan kuat Data Scientist (Statistika, Power BI, Analisis Data, Tableau, SQL): jumlah NPMI 5 pemicu terkuat itu 2,3 (dari 16 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `JST-81228344-S09` (jobstreet, tambahan): “experience with **excel**, powerpoint, tableau, sql, and programming languages (i.e., hadoop, mapreduce or other big data frameworks, java) and statistical modeling (sas, r, and phyton);”
- `JST-82616211-S22` (jobstreet, tambahan): “logistic regression, decision trees, random forests, markov chains, support vector machines, clustering, principal component analysis, factor analysis, etc. demonstrated experience in planning,&nbsp;organizing, and managing multiple and concurrent analytics projects with diverse&nbsp;cross-functional stakeholders strong internal team and external client stakeholder management with a collaborative,”

**Negatif: mengapa bukan skill inti: Kerja Sama Tim** (`rsbp explain --role "Data Scientist" --entity "Kerja Sama Tim" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Kerja Sama Tim adalah bagian (PART_OF) dari domain Professional Skills; rantainya: Kerja Sama Tim → Professional Skills |
| R3 Skill inti | ✗ | Kerja Sama Tim bukan skill inti Data Scientist: proporsi 4,3% < 5,0%. |
| R4 Skill pelengkap | ✗ | Kerja Sama Tim sudah menjadi kebutuhan kuat Data Scientist (frekuensi 34), jadi bukan pelengkap. |

- `GLI-708f1363-T` (glints, tambahan): “['Python', 'Marketing Intelligence', 'Customer Insights', 'Scikit-learn', '**Cross-Functional** Collaboration', 'SQL', 'Data Visualization And Reporting', 'Predictive Analytics', 'TensorFlow', 'Machine Learning', 'Research And Innovation', 'Ai Applications']”
- `GLI-ef7a8c21-T` (glints, tambahan): “['Data Engineering', 'Machine Learning', '**Teamwork**', 'Python', 'Data Analytics']”

**Negatif: kandidat, bukan kebutuhan pasti: Looker Studio** (`rsbp explain --role "Data Scientist" --entity "Looker Studio" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Looker Studio diwarisi ke domain lewat rantai ISA: Looker Studio → BI & Visualization Tool → Data Analytics → Data & AI |
| R2 Teknologi implisit | ✓ | Looker Studio hanya disimpulkan dari taksonomi (Looker Studio → BI & Visualization Tool → Data Analytics): domainnya dibutuhkan Data Scientist, tetapi Looker Studio tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✓ | Looker Studio berasosiasi kuat dengan kebutuhan kuat Data Scientist (Tableau, Visualisasi Data, Power BI, SQL, Statistika): jumlah NPMI 5 pemicu terkuat itu 2,1 (dari 8 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- Tidak ada kalimat non-test yang menyebut Looker Studio pada entri Data Scientist; justifikasinya rantai dan angka.

### AI/ML Engineer

`rsbp explain --role "AI/ML Engineer" --teks` · 616 entri ditetapkan ke AI/ML Engineer: 517 dari judul lowongan, 98 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: Python** (`rsbp explain --role "AI/ML Engineer" --entity "Python" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Python diwarisi ke domain lewat rantai ISA: Python → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | Python berada di bawah domain Programming Language yang dibutuhkan AI/ML Engineer (Python → Programming Language) DAN disebut bersama peran ini di 46 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | Python sudah menjadi kebutuhan kuat AI/ML Engineer (frekuensi 46), jadi bukan pelengkap. |

- `GLI-caa7f785-T` (glints, tambahan): “['R Programming', '**Python**', 'TensorFlow', 'Scala', 'Hadoop', 'Google Cloud Platform', 'PyTorch', 'Artificial Intelligence', 'Machine Learning', 'Scikit-learn', 'SQL']”
- `JST-75872002-S04` (jobstreet, tambahan): “advanced proficiency with **python**, java, and r code.”

**R3 skill inti: Kecerdasan Buatan** (`rsbp explain --role "AI/ML Engineer" --entity "Kecerdasan Buatan" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Kecerdasan Buatan adalah bagian (PART_OF) dari domain Machine Learning & AI; rantainya: Kecerdasan Buatan → Machine Learning & AI → Data & AI |
| R3 Skill inti | ✓ | Kecerdasan Buatan muncul di 230 dari 616 entri AI/ML Engineer (37,3%), memenuhi ambang frekuensi ≥ 12 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Kecerdasan Buatan sudah menjadi kebutuhan kuat AI/ML Engineer (frekuensi 230), jadi bukan pelengkap. |

- `MEN-S0600` (mendeley, primer): “Menerapkan model **AI** & ML, termasuk menggunakan Hugging Face.”
- `MEN-S0724` (mendeley, primer): “Membuat serta mengembangkan pipeline machine learning berbasis data untuk mendukung fitur berbasis **AI**.”

**R4 pelengkap: Keras** (`rsbp explain --role "AI/ML Engineer" --entity "Keras" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Keras diwarisi ke domain lewat rantai ISA: Keras → ML Library → Machine Learning & AI → Data & AI |
| R2 Teknologi implisit | ✓ | Keras berada di bawah domain Machine Learning & AI yang dibutuhkan AI/ML Engineer (Keras → ML Library → Machine Learning & AI) DAN disebut bersama peran ini di 11 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✓ | Keras berasosiasi kuat dengan kebutuhan kuat AI/ML Engineer (PyTorch, TensorFlow, Scikit-learn, Machine Learning, Kecerdasan Buatan): jumlah NPMI 5 pemicu terkuat itu 2,8 (dari 5 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `JST-81596433-S12` (jobstreet, tambahan): “good understanding of deep learning frameworks such as tensorflow, **keras**, pytorch, mxnet, etc. experience in using computer vision libraries such as opencv, pil.”
- `JST-82339182-S02` (jobstreet, tambahan): “develop and implement ai and machine learning models and algorithms collaborate with data scientists to deploy models into production optimize ai and machine learning models for performance and scalability conduct data analysis and provide insights to support ai projects ensure the quality and accuracy of ai models and deliverables develop and maintain documentation for ai and machine learning pro”

**Negatif: mengapa bukan skill inti: Deep Learning** (`rsbp explain --role "AI/ML Engineer" --entity "Deep Learning" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Deep Learning adalah bagian (PART_OF) dari domain Machine Learning & AI; rantainya: Deep Learning → Machine Learning & AI → Data & AI |
| R3 Skill inti | ✗ | Deep Learning bukan skill inti AI/ML Engineer: proporsi 4,5% < 5,0%. |
| R4 Skill pelengkap | ✗ | Deep Learning sudah menjadi kebutuhan kuat AI/ML Engineer (frekuensi 28), jadi bukan pelengkap. |

- `JST-81292043-S04` (jobstreet, tambahan): “demonstrated experience in **deep learning** model: design, develop, train, and optimize.”
- `JST-81596433-S02` (jobstreet, tambahan): “a machine learning engineer trains, validates and evaluates machine learning and **deep learning** models which perform predictive tasks in various domains such as computer vision, natural language understanding and time-series analysis.”

**Negatif: kandidat, bukan kebutuhan pasti: TypeScript** (`rsbp explain --role "AI/ML Engineer" --entity "TypeScript" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | TypeScript diwarisi ke domain lewat rantai ISA: TypeScript → Programming Language → Software Development |
| R2 Teknologi implisit | ✓ | TypeScript hanya disimpulkan dari taksonomi (TypeScript → Programming Language): domainnya dibutuhkan AI/ML Engineer, tetapi TypeScript tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | TypeScript tidak masuk 10 pelengkap teratas AI/ML Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut TypeScript pada entri AI/ML Engineer; justifikasinya rantai dan angka.

### Database Administrator

`rsbp explain --role "Database Administrator" --teks` · 54 entri ditetapkan ke Database Administrator: 43 dari domain dominan dari entitas yang ditemukan, 10 dari judul lowongan, 1 dari sebutan peran di kalimat.

**R2 teknologi eksplisit: SQL** (`rsbp explain --role "Database Administrator" --entity "SQL" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | SQL diwarisi ke domain lewat rantai ISA: SQL → Query Language → Database → Data & AI |
| R2 Teknologi implisit | ✓ | SQL berada di bawah domain Database yang dibutuhkan Database Administrator (SQL → Query Language → Database) DAN disebut bersama peran ini di 16 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ | SQL sudah menjadi kebutuhan kuat Database Administrator (frekuensi 16), jadi bukan pelengkap. |

- `MEN-S0168` (mendeley, primer): “Menulis **SQL** query yang efisien dan berkontribusi pada database design”
- `MEN-S0737` (mendeley, primer): “Berpengalaman menggunakan database **SQL** & NoSQL (MySQL, PostgreSQL, MongoDB).”

**R3 skill inti: Manajemen Basis Data** (`rsbp explain --role "Database Administrator" --entity "Manajemen Basis Data" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Manajemen Basis Data adalah bagian (PART_OF) dari domain Database; rantainya: Manajemen Basis Data → Database → Data & AI |
| R3 Skill inti | ✓ | Manajemen Basis Data muncul di 26 dari 54 entri Database Administrator (48,1%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ | Manajemen Basis Data sudah menjadi kebutuhan kuat Database Administrator (frekuensi 26), jadi bukan pelengkap. |

- `MEN-S0006` (mendeley, primer): “**Mengelola database** MySQL untuk memastikan kinerja aplikasi optimal”
- `MEN-S0052` (mendeley, primer): “Membuat **mengelola database** untuk menyimpan data”

**R4 pelengkap: Optimasi Query** (`rsbp explain --role "Database Administrator" --entity "Optimasi Query" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Optimasi Query adalah bagian (PART_OF) dari domain Database; rantainya: Optimasi Query → Database → Data & AI |
| R3 Skill inti | ✗ | Optimasi Query bukan skill inti Database Administrator: frekuensi 2 < 3 dan proporsi 3,7% < 5,0%. |
| R4 Skill pelengkap | ✓ | Optimasi Query berasosiasi kuat dengan kebutuhan kuat Database Administrator (Microsoft SQL Server, Perancangan Basis Data, Manajemen Basis Data, SQL, PostgreSQL): jumlah NPMI 5 pemicu terkuat itu 1,8 (dari 6 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `WEB-2136-T` (webdev_linkedin, tambahan): “Data Architecture, Data Modeling, Database Design, Database Development, Databases, PostgreSQL, **Query Optimization**, Query Writing, SQL, and Stored Procedures”
- `WEB-2256-T` (webdev_linkedin, tambahan): “Data Architecture, Data Modeling, Database Design, Database Development, Databases, PostgreSQL, **Query Optimization**, SQL, SharePoint Server, and Stored Procedures”

**Negatif: mengapa bukan skill inti: Basis Data Relasional** (`rsbp explain --role "Database Administrator" --entity "Basis Data Relasional" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Basis Data Relasional adalah bagian (PART_OF) dari domain Database; rantainya: Basis Data Relasional → Database → Data & AI |
| R3 Skill inti | ✗ | Basis Data Relasional bukan skill inti Database Administrator: frekuensi 2 < 3 dan proporsi 3,7% < 5,0%. |
| R4 Skill pelengkap | ✓ | Basis Data Relasional berasosiasi kuat dengan kebutuhan kuat Database Administrator (PostgreSQL, Basis Data NoSQL, SQL, Manajemen Basis Data, MySQL): jumlah NPMI 5 pemicu terkuat itu 1,8 (dari 7 pemicu), artinya muncul bersama lebih sering daripada kebetulan. Ia belum menjadi kebutuhan kuat peran ini, sehingga direkomendasikan sebagai pelengkap. |

- `MEN-S0099` (mendeley, primer): “Mengelola mengoptimalkan **database relasional** seperti PostgreSQL/MySQL NoSQL seperti MongoDB”
- `JST-82738896-S03` (jobstreet, tambahan): “qualification bachelor's degree in mathematics, statistics, computer science and engineering min. 3 years working experiences as a same background advance in phyton, r, sas, **rdbms** (sql server, oracle, postgre), no sql (monggo, casandra), bi (power bi, tableau)”

**Negatif: kandidat, bukan kebutuhan pasti: Cassandra** (`rsbp explain --role "Database Administrator" --entity "Cassandra" --teks`)

| Aturan | Hasil | Penjelasan |
|---|:---:|---|
| R1 Pewarisan domain | ✓ | Cassandra diwarisi ke domain lewat rantai ISA: Cassandra → NoSQL Database → Database → Data & AI |
| R2 Teknologi implisit | ✓ | Cassandra hanya disimpulkan dari taksonomi (Cassandra → NoSQL Database → Database): domainnya dibutuhkan Database Administrator, tetapi Cassandra tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ | Cassandra tidak masuk 10 pelengkap teratas Database Administrator: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah NPMI-nya kalah. |

- Tidak ada kalimat non-test yang menyebut Cassandra pada entri Database Administrator; justifikasinya rantai dan angka.

## 5. Gambar jalur penjelasan (Neo4j)

Peran terbesar irisan ini, **Data Engineer**, dengan kueri `graf_penjelasan_*` dari `cypher/50-penjelasan.cypher`
(parameter sama dengan tabel di atas). Tabel pendamping tiap gambar ada di berkas `.csv` dengan nama sama.

![Data Engineer · SQL (teknologi)](../gambar/irisan/data-engineer-teknologi.png)

![Data Engineer · ETL & Pipeline Data (skill)](../gambar/irisan/data-engineer-skill.png)

![Data Engineer · Amazon Redshift (pelengkap)](../gambar/irisan/data-engineer-pelengkap.png)

## 6. Posisi entitas irisan di jaringan (centrality dan komunitas)

80 dari 354 entitas jaringan berada di domain milik irisan ini. Sebaran komunitasnya:
komunitas 1: 64, komunitas 0: 8, komunitas 2: 7, komunitas 3: 1.

| Entitas | Label | Frekuensi | Degree centrality | Betweenness | PageRank | Komunitas |
|---|---|---:|---:|---:|---:|---:|
| SQL | Technology | 530 | 0,652 | 0,0431 | 0,0257 | 1 |
| MySQL | Technology | 268 | 0,538 | 0,0169 | 0,0149 | 2 |
| Manajemen Basis Data | Skill | 272 | 0,527 | 0,0206 | 0,0124 | 1 |
| PostgreSQL | Technology | 151 | 0,476 | 0,0099 | 0,0085 | 2 |
| ETL & Pipeline Data | Skill | 226 | 0,374 | 0,0109 | 0,0079 | 1 |
| Machine Learning | Skill | 240 | 0,354 | 0,0063 | 0,0074 | 1 |
| Kecerdasan Buatan | Skill | 360 | 0,346 | 0,0073 | 0,0071 | 1 |
| Microsoft SQL Server | Technology | 136 | 0,385 | 0,0046 | 0,0070 | 0 |
| Perancangan Basis Data | Skill | 122 | 0,408 | 0,0061 | 0,0059 | 1 |
| Basis Data NoSQL | Skill | 93 | 0,360 | 0,0030 | 0,0052 | 2 |

Tafsir: entitas irisan paling banyak berada di komunitas 1 (64 dari 80). Entitas dengan PageRank tertinggi adalah SQL; entitas dengan betweenness tinggi menjadi jembatan ke komunitas lain, sedangkan entitas berfrekuensi tinggi tetapi berbetweenness rendah adalah kebutuhan inti yang terkumpul di satu komunitas.


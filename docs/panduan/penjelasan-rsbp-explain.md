# Panduan `rsbp explain`: explanation & justification

> Panduan memakai perintah `rsbp explain` untuk menjawab *mengapa* sistem menyimpulkan sebuah
> kebutuhan peran, lengkap dengan penjelasan semua peran dan contoh per entitas. Versi Word (contoh):
> `Contoh-Hasil-Explain-FP-RSBP.docx`. Penjelasan yang sama di Neo4j Browser ada di
> [kueri-penjelasan-neo4j.md](kueri-penjelasan-neo4j.md).

Data: kamus beku v2, 12 Desember 2026 (23 JobRole, 90 Skill, 294 Technology). Semua contoh
di bawah adalah keluaran asli perintah, bukan ketikan manual. Pembagian irisan anggota tetap dipakai
sebagai label (pemilik aturan dan peran), tetapi isinya mencakup semua peran.

## Daftar isi

1. [Apa yang dilakukan `rsbp explain`](#1-apa-yang-dilakukan-rsbp-explain)
2. [Persiapan](#2-persiapan)
3. [Cara menjalankan](#3-cara-menjalankan)
4. [Cara membaca hasil](#4-cara-membaca-hasil)
5. [Ringkasan semua peran](#5-ringkasan-semua-peran)
6. [Contoh penjelasan satu entitas](#6-contoh-penjelasan-satu-entitas)
7. [Hubungan dengan Neo4j](#7-hubungan-dengan-neo4j)
8. [Masalah umum](#8-masalah-umum)

## 1. Apa yang dilakukan `rsbp explain`

Perintah ini menjawab dua jenis pertanyaan:

- **Ringkasan peran**: *apa kebutuhan peran X, dan mengapa?* (hanya `--role`).
- **Satu entitas**: *mengapa skill/teknologi Y terkait peran X?* (`--role` dan `--entity`).

Setiap jawaban menunjukkan aturan mana yang dipakai, jalur taksonominya, angka terhadap ambang,
dan kalimat lowongan asli sebagai justifikasi. Logika aturannya sama dengan aturan Cypher di Neo4j
(untuk 23 peran tidak ada perbedaan status teknologi maupun skill inti).

| Aturan | Pertanyaan yang dijawab | Pemilik (irisan) |
|---|---|---|
| R1 Pewarisan domain | Domain apa yang dibutuhkan, dan lewat rantai ISA/PART_OF apa entitas sampai ke domain itu? | Andie (Web & Desain) |
| R2 Teknologi implisit | Apakah teknologi ini **eksplisit** (disebut bersama peran) atau hanya **kandidat** dari taksonomi? | Hisyam (Infrastruktur & Keamanan) |
| R3 Skill inti | Apakah skill ini **inti**: frekuensi dan proporsinya melewati ambang peran? | Agil (Data & Bisnis) |
| R4 Skill pelengkap | Apakah entitas ini **pelengkap** yang sering muncul bersama kebutuhan kuat peran? | Maulana (Rekayasa PL & Enterprise) |
| R5 Penetapan JobRole | Bagaimana entri lowongan ditetapkan ke peran ini (judul, sebutan di kalimat, domain dominan)? | Pradipta (Data Engineering & AI) |

Entitas **Technology** diperiksa dengan R5, R1, R2, R4. Entitas **Skill** diperiksa dengan R5, R1, R3, R4.

## 2. Persiapan

`rsbp explain` membaca berkas basis pengetahuan secara lokal, jadi **tidak perlu Neo4j atau Docker**.

1. Buka PowerShell di folder repo `FP-RSBP`, lalu aktifkan venv:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

2. Pastikan hasil ekstraksi sudah ada di `data/processed/` (`nodes.csv`, `edges.csv`, `entries.csv`,
   `evidence.csv`, `entry_predictions.csv`). Jika belum ada atau kamus baru diubah, jalankan ulang:

   ```powershell
   rsbp preprocess
   rsbp extract
   ```

3. Uji cepat bahwa perintahnya tersedia:

   ```powershell
   rsbp explain --help
   ```

## 3. Cara menjalankan

| Opsi | Wajib | Arti |
|---|---|---|
| `--role "<peran>"` | ya | Nama JobRole persis seperti di kamus (lihat [daftar peran](#5-ringkasan-semua-peran)). |
| `--entity "<nama>"` | tidak | Skill/Technology yang ditanyakan, memakai **nama baku** (bukan alias). Kosongkan untuk ringkasan peran. |
| `--max-evidence N` | tidak | Jumlah kalimat bukti yang ditampilkan (default 2). |
| `--teks` | tidak | Cetak sebagai teks Markdown. Tanpa opsi ini keluarannya JSON (untuk diolah skrip). |
| `--include-test` | tidak | Ikutkan kalimat dari split test. **Jangan dipakai** saat menyetel aturan atau kamus. |

Contoh:

```powershell
rsbp explain --role "Data Analyst" --teks
rsbp explain --role "Backend Developer" --entity "Laravel" --teks
rsbp explain --role "QA Engineer" --entity "Pengujian Perangkat Lunak" --max-evidence 5 --teks
```

Setiap pemanggilan juga menyimpan hasilnya ke `reports/explanation/<peran>__<entitas>.md`
(misalnya `reports/explanation/Backend_Developer__Laravel.md`), sehingga bisa langsung dikutip di laporan.
Keluaran juga boleh dialihkan ke berkas, dan hasilnya tetap UTF-8 (tanda ✓ dan → aman):

```powershell
rsbp explain --role "Cloud Engineer" --entity "Git" --teks > hasil-git.md
```

## 4. Cara membaca hasil

- **✓** berarti kesimpulan aturan itu berlaku; **✗** berarti tidak berlaku, dan alasannya tetap ditulis.
  Kesimpulan negatif sama pentingnya: ia menjelaskan *mengapa bukan*.
- Panah `A → B → C` adalah rantai taksonomi (ISA untuk teknologi, PART_OF lalu ISA untuk skill).
- Ambang R3 berbeda per peran: frekuensi minimal diambil dari kuartil atas frekuensi skill peran itu
  (minimal 3), dan proporsi minimal 5%. Karena itu Data Analyst memakai ambang 20, sedangkan QA Engineer 3.
- **Status R2:** *eksplisit* berarti teknologi pernah disebut bersama peran (ada bukti); *kandidat*
  berarti hanya disimpulkan dari taksonomi dan **bukan kebutuhan pasti**.
- **Skor R4** adalah jumlah *lift* terhadap kebutuhan kuat peran: lift = bobot × N / (frekuensi x × frekuensi y).
  Nilai di atas 1 berarti dua entitas muncul bersama lebih sering daripada kebetulan.
- Di bagian justifikasi, kata yang **ditebalkan** (`[[...]]` pada keluaran teks) adalah penyebutan yang dikenali
  sistem pada kalimat asli. Kalimat korpus primer didahulukan, dan kalimat split test tidak ditampilkan.
- Salah eja di kalimat asli tetap dikenali lewat alias kamus (contoh: *Lavarel* → Laravel).

## 5. Ringkasan semua peran

Ke-23 peran di basis pengetahuan, diurutkan menurut abjad. Klik nama peran untuk penjelasan
lengkapnya. *Ambang R3* adalah frekuensi minimal dan proporsi minimal agar sebuah skill disebut inti.

| Peran | Irisan (anggota) | Entri | Domain | Teknologi eksplisit / kandidat | Ambang R3 | Skill inti | Pelengkap teratas |
|---|---|---:|---|:---:|---|---:|---|
| [AI/ML Engineer](#peran-ai-ml-engineer) | Data Engineering & AI (Pradipta) | 616 | Machine Learning & AI, Programming Language | 30 / 22 | ≥ 12; ≥ 5% | 8 | Keras |
| [Backend Developer](#peran-backend-developer) | Web & Desain (Andie) | 960 | Backend, Database, Programming Language | 63 / 26 | ≥ 26; ≥ 5% | 5 | AJAX |
| [Business Analyst](#peran-business-analyst) | Data & Bisnis (Agil) | 75 | Business Analysis, Project Management | 1 / 8 | ≥ 6; ≥ 5% | 11 | Jira |
| [Cloud Engineer](#peran-cloud-engineer) | Infrastruktur & Keamanan (Hisyam) | 17 | Cloud Computing, DevOps | 6 / 29 | ≥ 3; ≥ 5% | 3 | Amazon Redshift |
| [Data Analyst](#peran-data-analyst) | Data & Bisnis (Agil) | 1812 | Data Analytics, Database | 23 / 13 | ≥ 21; ≥ 5% | 6 | Matplotlib |
| [Data Annotator](#peran-data-annotator) | Data & Bisnis (Agil) | 16 | Machine Learning & AI | 0 / 25 | ≥ 6; ≥ 5% | 2 | Hugging Face |
| [Data Engineer](#peran-data-engineer) | Data Engineering & AI (Pradipta) | 1002 | Cloud Computing, Data Engineering, Database | 38 / 11 | ≥ 20; ≥ 5% | 6 | Amazon Redshift |
| [Data Scientist](#peran-data-scientist) | Data Engineering & AI (Pradipta) | 791 | Data Analytics, Machine Learning & AI | 19 / 26 | ≥ 14; ≥ 5% | 6 | Matplotlib |
| [Database Administrator](#peran-database-administrator) | Data Engineering & AI (Pradipta) | 54 | Database | 8 / 8 | ≥ 3; ≥ 5% | 3 | Cassandra |
| [DevOps Engineer](#peran-devops-engineer) | Infrastruktur & Keamanan (Hisyam) | 56 | Cloud Computing, DevOps | 12 / 23 | ≥ 3; ≥ 5% | 13 | Kubernetes |
| [ERP Developer](#peran-erp-developer) | Rekayasa PL & Enterprise (Maulana) | 171 | Backend, Enterprise Systems | 12 / 41 | ≥ 4; ≥ 5% | 3 | Phabricator |
| [Frontend Developer](#peran-frontend-developer) | Web & Desain (Andie) | 504 | Frontend, Programming Language, UI/UX Design | 32 / 23 | ≥ 9; ≥ 5% | 5 | AJAX |
| [Full Stack Developer](#peran-full-stack-developer) | Web & Desain (Andie) | 422 | Backend, Database, Frontend | 46 / 36 | ≥ 9; ≥ 5% | 6 | AJAX |
| [IT Consultant](#peran-it-consultant) | Rekayasa PL & Enterprise (Maulana) | 246 | Business Analysis, Enterprise Systems | 2 / 5 | ≥ 5; ≥ 5% | 4 | Hugging Face |
| [IT Support Specialist](#peran-it-support-specialist) | Infrastruktur & Keamanan (Hisyam) | 84 | IT Support, Networking & System Administration | 3 / 16 | ≥ 3; ≥ 5% | 4 | jQuery |
| [Mobile Developer](#peran-mobile-developer) | Rekayasa PL & Enterprise (Maulana) | 401 | Mobile Development, Programming Language | 22 / 15 | ≥ 9; ≥ 5% | 2 | Objective-C |
| [Network & System Administrator](#peran-network-system-administrator) | Infrastruktur & Keamanan (Hisyam) | 66 | Networking & System Administration | 11 / 8 | ≥ 3; ≥ 5% | 7 | Bash |
| [Project Manager](#peran-project-manager) | Data & Bisnis (Agil) | 68 | Business Analysis, Project Management | 2 / 7 | ≥ 5; ≥ 5% | 8 | Jira |
| [QA Engineer](#peran-qa-engineer) | Rekayasa PL & Enterprise (Maulana) | 51 | Quality Assurance | 7 / 10 | ≥ 3; ≥ 5% | 8 | Praktik DevOps |
| [Security Engineer](#peran-security-engineer) | Infrastruktur & Keamanan (Hisyam) | 59 | Cybersecurity, Networking & System Administration | 4 / 24 | ≥ 3; ≥ 5% | 6 | Firewall |
| [Software Engineer](#peran-software-engineer) | Rekayasa PL & Enterprise (Maulana) | 912 | Backend, Database, Programming Language | 59 / 30 | ≥ 15; ≥ 5% | 5 | C |
| [UI/UX Designer](#peran-ui-ux-designer) | Web & Desain (Andie) | 76 | UI/UX Design | 6 / 2 | ≥ 3; ≥ 5% | 3 | Canva |
| [Web Developer](#peran-web-developer) | Web & Desain (Andie) | 337 | Backend, Frontend | 31 / 35 | ≥ 8; ≥ 5% | 7 | AJAX |

<a id="peran-ai-ml-engineer"></a>

### 5.1 AI/ML Engineer

*Irisan Data Engineering & AI (Pradipta)*

```powershell
rsbp explain --role "AI/ML Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 616 entri ditetapkan ke AI/ML Engineer: 517 dari judul lowongan, 98 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | AI/ML Engineer membutuhkan domain Machine Learning & AI → Data & AI; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 30 teknologi eksplisit (disebut bersama peran), misalnya Python (46), PyTorch (31), TensorFlow (30), Scikit-learn (18), Keras (11); 22 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 12 dan proporsi ≥ 5,0%): Kecerdasan Buatan (230; 37,3%), Machine Learning (116; 18,8%), Kerja Sama Tim (52; 8,4%), Computer Vision (50; 8,1%), Deployment Aplikasi (42; 6,8%), Generative AI (34; 5,5%), Komunikasi (33; 5,4%), Analisis Data (31; 5,0%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Keras (lift 543,7, karena PyTorch, TensorFlow, Scikit-learn); OpenCV (lift 334,9, karena PyTorch, TensorFlow); XGBoost (lift 330,0, karena Scikit-learn, Python); OpenAI API (lift 151,0, karena Generative AI, Microsoft Azure, AWS); Pandas (lift 125,5, karena Scikit-learn, Python, Machine Learning). |

<a id="peran-backend-developer"></a>

### 5.2 Backend Developer

*Irisan Web & Desain (Andie)*

```powershell
rsbp explain --role "Backend Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 960 entri ditetapkan ke Backend Developer: 881 dari judul lowongan, 69 dari domain dominan dari entitas yang ditemukan, 10 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Backend Developer membutuhkan domain Backend → Software Development; Database → Data & AI; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 63 teknologi eksplisit (disebut bersama peran), misalnya Java (130), .NET (88), JavaScript (87), SQL (86), PHP (78); 26 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 26 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (160; 16,7%), Pengembangan Backend (154; 16,0%), Komunikasi (59; 6,2%), Pemrograman Berorientasi Objek (55; 5,7%), Manajemen Basis Data (50; 5,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: AJAX (lift 235,2, karena Perancangan API, Pemrograman Berorientasi Objek, Laravel); MongoDB (lift 230,3, karena Basis Data NoSQL, Node.js, PostgreSQL); Hibernate (lift 220,0, karena Spring Boot, Pemrograman Berorientasi Objek, Java); RabbitMQ (lift 210,8, karena Spring Boot, Go, Clean Code); JSON (lift 210,7, karena Perancangan API, REST API, Pemrograman Berorientasi Objek). |

<a id="peran-business-analyst"></a>

### 5.3 Business Analyst

*Irisan Data & Bisnis (Agil)*

```powershell
rsbp explain --role "Business Analyst" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 75 entri ditetapkan ke Business Analyst: 54 dari judul lowongan, 19 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Business Analyst membutuhkan domain Business Analysis → Business & Management; Project Management → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 1 teknologi eksplisit (disebut bersama peran), misalnya Jira (4); 8 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 6 dan proporsi ≥ 5,0%): Analisis Bisnis (20; 26,7%), Analisis Kebutuhan (19; 25,3%), Komunikasi (11; 14,7%), Analisis Proses Bisnis (10; 13,3%), Kerja Sama Tim (8; 10,7%), Manajemen Proyek (7; 9,3%), Metodologi Agile (7; 9,3%), Analisis Data (6; 8,0%), Bahasa Inggris (6; 8,0%), Pemodelan Sistem (6; 8,0%), Sistem ERP (6; 8,0%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Jira (lift 90,7, karena Analisis Bisnis, Metodologi Agile); Odoo (lift 85,6, karena Sistem ERP); Jenkins (lift 48,2, karena Manajemen Proyek, Metodologi Agile, SQL); Arsitektur Perangkat Lunak (lift 43,2, karena Analisis Kebutuhan, Pemodelan Sistem, Metodologi Agile); Confluence (lift 41,3, karena Metodologi Agile). |

<a id="peran-cloud-engineer"></a>

### 5.4 Cloud Engineer

*Irisan Infrastruktur & Keamanan (Hisyam)*

```powershell
rsbp explain --role "Cloud Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 17 entri ditetapkan ke Cloud Engineer: 13 dari judul lowongan, 4 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | Cloud Engineer membutuhkan domain Cloud Computing → Infrastructure & Operations; DevOps → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 6 teknologi eksplisit (disebut bersama peran), misalnya AWS (4), Google Cloud Platform (3), Microsoft Azure (3), Kubernetes (2), Grafana (1); 29 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Komunikasi (6; 35,3%), Komputasi Awan (5; 29,4%), Bahasa Inggris (3; 17,6%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Amazon Redshift (lift 113,6, karena AWS, Microsoft Azure, Google Cloud Platform); Google BigQuery (lift 104,9, karena Komputasi Awan, Google Cloud Platform, AWS); Amazon Kinesis (lift 104,0, karena Microsoft Azure, AWS); Containerization (lift 84,8, karena Google Cloud Platform, Komputasi Awan, AWS); Kubernetes (lift 76,3, karena Google Cloud Platform, Microsoft Azure, Komputasi Awan). |

<a id="peran-data-analyst"></a>

### 5.5 Data Analyst

*Irisan Data & Bisnis (Agil)*

```powershell
rsbp explain --role "Data Analyst" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 1812 entri ditetapkan ke Data Analyst: 1704 dari judul lowongan, 106 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Data Analyst membutuhkan domain Data Analytics → Data & AI; Database → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 23 teknologi eksplisit (disebut bersama peran), misalnya Microsoft Excel (150), SQL (142), Power BI (88), Tableau (76), Looker Studio (22); 13 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 21 dan proporsi ≥ 5,0%): Analisis Data (444; 24,5%), Statistika (191; 10,5%), Komunikasi (148; 8,2%), Pelaporan Data (143; 7,9%), Visualisasi Data (127; 7,0%), Kerja Sama Tim (125; 6,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Matplotlib (lift 197,6, karena R, Tableau, Power BI); Google Sheets (lift 195,9, karena Looker Studio, Microsoft Excel, Entri dan Administrasi Data); Google Workspace (lift 190,6, karena Microsoft Office, Microsoft Excel, Statistika); SAS (lift 180,3, karena R, Tableau, Microsoft Excel); Metabase (lift 179,4, karena Looker Studio, Tableau, Power BI). |

<a id="peran-data-annotator"></a>

### 5.6 Data Annotator

*Irisan Data & Bisnis (Agil)*

```powershell
rsbp explain --role "Data Annotator" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 16 entri ditetapkan ke Data Annotator: 16 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | Data Annotator membutuhkan domain Machine Learning & AI → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 0 teknologi eksplisit (disebut bersama peran), misalnya ; 25 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 6 dan proporsi ≥ 5,0%): Anotasi Data (6; 37,5%), Kecerdasan Buatan (6; 37,5%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Hugging Face (lift 21,6, karena Kecerdasan Buatan); LangChain (lift 20,2, karena Kecerdasan Buatan); OpenAI API (lift 13,5, karena Kecerdasan Buatan); Amazon SageMaker (lift 11,6, karena Kecerdasan Buatan); Computer Vision (lift 10,6, karena Kecerdasan Buatan). |

<a id="peran-data-engineer"></a>

### 5.7 Data Engineer

*Irisan Data Engineering & AI (Pradipta)*

```powershell
rsbp explain --role "Data Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 1002 entri ditetapkan ke Data Engineer: 980 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Data Engineer membutuhkan domain Cloud Computing → Infrastructure & Operations; Data Engineering → Data & AI; Database → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 38 teknologi eksplisit (disebut bersama peran), misalnya SQL (89), AWS (39), Apache Spark (33), Google Cloud Platform (31), Hadoop (29); 11 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 20 dan proporsi ≥ 5,0%): ETL & Pipeline Data (163; 16,3%), Analisis Data (93; 9,3%), Rekayasa Data (81; 8,1%), Data Warehousing (72; 7,2%), Kerja Sama Tim (68; 6,8%), Perancangan Basis Data (60; 6,0%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Amazon Redshift (lift 504,8, karena Google BigQuery, Apache Spark, Apache Airflow); Apache Hive (lift 451,6, karena Hadoop, Apache Spark, Pemrosesan Big Data); dbt (lift 341,5, karena Apache Airflow, Google BigQuery, Apache Spark); Kafka (lift 270,0, karena Apache Spark, Apache Airflow, Hadoop); Talend (lift 239,6, karena Apache Airflow, Hadoop, ETL & Pipeline Data). |

<a id="peran-data-scientist"></a>

### 5.8 Data Scientist

*Irisan Data Engineering & AI (Pradipta)*

```powershell
rsbp explain --role "Data Scientist" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 791 entri ditetapkan ke Data Scientist: 788 dari judul lowongan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Data Scientist membutuhkan domain Data Analytics → Data & AI; Machine Learning & AI → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 19 teknologi eksplisit (disebut bersama peran), misalnya Power BI (17), Tableau (15), Scikit-learn (12), TensorFlow (11), PyTorch (11); 26 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 14 dan proporsi ≥ 5,0%): Analisis Data (116; 14,7%), Sains Data (86; 10,9%), Statistika (74; 9,4%), Machine Learning (69; 8,7%), Komunikasi (49; 6,2%), Kecerdasan Buatan (41; 5,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Matplotlib (lift 186,9, karena R, Tableau, Power BI); Looker (lift 164,4, karena Tableau, Power BI, Visualisasi Data); SAS (lift 152,8, karena R, Tableau, SQL); Streamlit (lift 149,4, karena Tableau, Power BI); Looker Studio (lift 130,1, karena Tableau, Power BI, Visualisasi Data). |

<a id="peran-database-administrator"></a>

### 5.9 Database Administrator

*Irisan Data Engineering & AI (Pradipta)*

```powershell
rsbp explain --role "Database Administrator" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 54 entri ditetapkan ke Database Administrator: 43 dari domain dominan dari entitas yang ditemukan, 10 dari judul lowongan, 1 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Database Administrator membutuhkan domain Database → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 8 teknologi eksplisit (disebut bersama peran), misalnya SQL (16), MySQL (15), PostgreSQL (13), Microsoft SQL Server (9), Oracle Database (5); 8 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Manajemen Basis Data (26; 48,1%), Perancangan Basis Data (5; 9,3%), Basis Data NoSQL (4; 7,4%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Cassandra (lift 106,6, karena MongoDB, Basis Data NoSQL); Struts (lift 92,8, karena Oracle Database, MySQL); Jenkins (lift 92,6, karena Oracle Database, MongoDB, Basis Data NoSQL); Redis (lift 79,7, karena MongoDB, MySQL, Basis Data NoSQL); Optimasi Query (lift 76,0, karena Microsoft SQL Server, Perancangan Basis Data, Manajemen Basis Data). |

<a id="peran-devops-engineer"></a>

### 5.10 DevOps Engineer

*Irisan Infrastruktur & Keamanan (Hisyam)*

```powershell
rsbp explain --role "DevOps Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 56 entri ditetapkan ke DevOps Engineer: 33 dari domain dominan dari entitas yang ditemukan, 23 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | DevOps Engineer membutuhkan domain Cloud Computing → Infrastructure & Operations; DevOps → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 12 teknologi eksplisit (disebut bersama peran), misalnya Git (9), Docker (8), AWS (4), Google Cloud Platform (3), Jenkins (3); 23 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Monitoring Sistem (10; 17,9%), CI/CD (9; 16,1%), Deployment Aplikasi (9; 16,1%), Pengembangan Perangkat Lunak (9; 16,1%), Praktik DevOps (8; 14,3%), Komunikasi (7; 12,5%), Troubleshooting (4; 7,1%), Containerization (3; 5,4%), Dokumentasi Teknis (3; 5,4%), Keamanan Informasi (3; 5,4%), Kerja Sama Tim (3; 5,4%), Pemecahan Masalah (3; 5,4%), Pengujian Otomatis (3; 5,4%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Kubernetes (lift 329,2, karena Containerization, Docker, Jenkins); Virtualisasi (lift 254,3, karena Containerization, Docker); GitLab (lift 181,0, karena Jenkins, Git, Pengembangan Perangkat Lunak); Microsoft Azure (lift 157,9, karena Google Cloud Platform, AWS, Containerization); Penyusunan Test Case (lift 124,0, karena Pengujian Otomatis, Komunikasi, Pengembangan Perangkat Lunak). |

<a id="peran-erp-developer"></a>

### 5.11 ERP Developer

*Irisan Rekayasa PL & Enterprise (Maulana)*

```powershell
rsbp explain --role "ERP Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 171 entri ditetapkan ke ERP Developer: 162 dari judul lowongan, 9 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | ERP Developer membutuhkan domain Backend → Software Development; Enterprise Systems → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 12 teknologi eksplisit (disebut bersama peran), misalnya Odoo (17), Salesforce (16), SAP (7), ABAP (6), Laravel (4); 41 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 4 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (19; 11,1%), Sistem ERP (18; 10,5%), Komunikasi (12; 7,0%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Phabricator (lift 150,6, karena Basis Data Relasional, Pengembangan Perangkat Lunak); SOAP (lift 114,6, karena Salesforce, CSS, HTML); CodeIgniter (lift 108,6, karena Laravel, PHP, CSS); jQuery (lift 103,3, karena CSS, HTML, PHP); AJAX (lift 96,5, karena Laravel, CSS, HTML). |

<a id="peran-frontend-developer"></a>

### 5.12 Frontend Developer

*Irisan Web & Desain (Andie)*

```powershell
rsbp explain --role "Frontend Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 504 entri ditetapkan ke Frontend Developer: 437 dari judul lowongan, 64 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Frontend Developer membutuhkan domain Frontend → Software Development; Programming Language → Software Development; UI/UX Design → Design. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 32 teknologi eksplisit (disebut bersama peran), misalnya JavaScript (126), React (116), HTML (114), CSS (113), Angular (43); 23 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 9 dan proporsi ≥ 5,0%): Pengembangan Frontend (95; 18,9%), Perancangan UI/UX (41; 8,1%), Pemrograman Web (36; 7,1%), Pengembangan Perangkat Lunak (36; 7,1%), Desain Responsif (26; 5,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: AJAX (lift 251,6, karena jQuery, Bootstrap, Pemrograman Berorientasi Objek); Firebase (lift 220,7, karena Desain Responsif, React Native, TypeScript); Webpack (lift 216,4, karena Redux, React); CodeIgniter (lift 202,7, karena jQuery, PHP, Bootstrap); XML (lift 197,0, karena Pemrograman Berorientasi Objek, Bootstrap, jQuery). |

<a id="peran-full-stack-developer"></a>

### 5.13 Full Stack Developer

*Irisan Web & Desain (Andie)*

```powershell
rsbp explain --role "Full Stack Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 422 entri ditetapkan ke Full Stack Developer: 420 dari judul lowongan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Full Stack Developer membutuhkan domain Backend → Software Development; Database → Data & AI; Frontend → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 46 teknologi eksplisit (disebut bersama peran), misalnya HTML (52), CSS (46), React (42), MySQL (41), Laravel (33); 36 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 9 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (71; 16,8%), Pengembangan Frontend (62; 14,7%), Pengembangan Backend (58; 13,7%), Komunikasi (40; 9,5%), Pengembangan Full Stack (40; 9,5%), Pemrograman Web (25; 5,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: AJAX (lift 277,6, karena jQuery, Pemrograman Berorientasi Objek, Laravel); Bootstrap (lift 254,6, karena jQuery, CSS, HTML); CodeIgniter (lift 245,0, karena jQuery, Laravel, PHP); XML (lift 227,0, karena Pemrograman Berorientasi Objek, jQuery, CSS); JSON (lift 225,8, karena jQuery, REST API, Pemrograman Berorientasi Objek). |

<a id="peran-it-consultant"></a>

### 5.14 IT Consultant

*Irisan Rekayasa PL & Enterprise (Maulana)*

```powershell
rsbp explain --role "IT Consultant" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 246 entri ditetapkan ke IT Consultant: 246 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | IT Consultant membutuhkan domain Business Analysis → Business & Management; Enterprise Systems → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 2 teknologi eksplisit (disebut bersama peran), misalnya SAP (2), Microsoft Dynamics (1); 5 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 5 dan proporsi ≥ 5,0%): Analisis Data (36; 14,6%), Kecerdasan Buatan (36; 14,6%), Komunikasi (26; 10,6%), Kerja Sama Tim (15; 6,1%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Hugging Face (lift 434,9, karena OpenAI API, Generative AI, Kecerdasan Buatan); Amazon Redshift (lift 352,4, karena Snowflake, AWS, Data Warehousing); Google Cloud Platform (lift 171,1, karena Microsoft Azure, AWS, Snowflake); Google BigQuery (lift 160,0, karena Snowflake, Data Warehousing, AWS); Amazon EMR (lift 146,1, karena Data Warehousing, AWS). |

<a id="peran-it-support-specialist"></a>

### 5.15 IT Support Specialist

*Irisan Infrastruktur & Keamanan (Hisyam)*

```powershell
rsbp explain --role "IT Support Specialist" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 84 entri ditetapkan ke IT Support Specialist: 74 dari domain dominan dari entitas yang ditemukan, 7 dari sebutan peran di kalimat, 3 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | IT Support Specialist membutuhkan domain IT Support → Infrastructure & Operations; Networking & System Administration → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 3 teknologi eksplisit (disebut bersama peran), misalnya Windows Server (2), Linux (1), Unix (1); 16 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Instalasi Perangkat (47; 56,0%), Troubleshooting (23; 27,4%), Dukungan Teknis (21; 25,0%), Pemeliharaan Aplikasi (10; 11,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: jQuery (lift 48,0, karena CSS, HTML, MySQL); AJAX (lift 45,2, karena CSS, MySQL, HTML); Sass (lift 43,8, karena CSS, HTML); Bootstrap (lift 40,1, karena CSS, HTML, MySQL); Tailwind CSS (lift 36,9, karena HTML, CSS, MySQL). |

<a id="peran-mobile-developer"></a>

### 5.16 Mobile Developer

*Irisan Rekayasa PL & Enterprise (Maulana)*

```powershell
rsbp explain --role "Mobile Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 401 entri ditetapkan ke Mobile Developer: 380 dari judul lowongan, 18 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Mobile Developer membutuhkan domain Mobile Development → Software Development; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 22 teknologi eksplisit (disebut bersama peran), misalnya Android (67), iOS (46), Java (39), Flutter (30), Kotlin (29); 15 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 9 dan proporsi ≥ 5,0%): Pengembangan Aplikasi Mobile (85; 21,2%), Pengembangan Perangkat Lunak (65; 16,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Objective-C (lift 406,9, karena Swift, iOS, Pola Arsitektur MVC/MVVM); XML (lift 211,7, karena JSON, Pemrograman Berorientasi Objek, Perancangan API); Dart (lift 181,7, karena Flutter, iOS, Android); AJAX (lift 168,3, karena Perancangan API, JSON, Pemrograman Berorientasi Objek); jQuery (lift 156,9, karena JSON, CSS, HTML). |

<a id="peran-network-system-administrator"></a>

### 5.17 Network & System Administrator

*Irisan Infrastruktur & Keamanan (Hisyam)*

```powershell
rsbp explain --role "Network & System Administrator" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 66 entri ditetapkan ke Network & System Administrator: 38 dari domain dominan dari entitas yang ditemukan, 28 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | Network & System Administrator membutuhkan domain Networking & System Administration → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 11 teknologi eksplisit (disebut bersama peran), misalnya Linux (13), Windows Server (7), LAN/WAN (7), Cisco (2), DNS (2); 8 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Administrasi Jaringan (22; 33,3%), Administrasi Server (12; 18,2%), Troubleshooting (10; 15,2%), Komunikasi (8; 12,1%), Pemeliharaan Aplikasi (6; 9,1%), Keamanan Informasi (5; 7,6%), Internet of Things (4; 6,1%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Bash (lift 80,6, karena Linux); Unix (lift 70,6, karena Linux); Instalasi Perangkat (lift 58,4, karena Windows Server, Administrasi Jaringan, Pemeliharaan Aplikasi); SIEM (lift 48,0, karena Keamanan Informasi); Firewall (lift 43,2, karena Keamanan Informasi). |

<a id="peran-project-manager"></a>

### 5.18 Project Manager

*Irisan Data & Bisnis (Agil)*

```powershell
rsbp explain --role "Project Manager" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 68 entri ditetapkan ke Project Manager: 53 dari judul lowongan, 12 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Project Manager membutuhkan domain Business Analysis → Business & Management; Project Management → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 2 teknologi eksplisit (disebut bersama peran), misalnya Jira (1), Confluence (1); 7 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 5 dan proporsi ≥ 5,0%): Manajemen Proyek (14; 20,6%), Metodologi Agile (14; 20,6%), Komunikasi (11; 16,2%), Kecerdasan Buatan (7; 10,3%), Pengembangan Perangkat Lunak (7; 10,3%), Kepemimpinan (5; 7,3%), Kerja Sama Tim (5; 7,3%), Pemecahan Masalah (5; 7,3%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Jira (lift 50,4, karena Metodologi Agile, PHP, JavaScript); Jenkins (lift 48,7, karena Manajemen Proyek, Metodologi Agile, Pengembangan Perangkat Lunak); JSON (lift 44,3, karena Manajemen Proyek, Metodologi Agile, PHP); Confluence (lift 41,3, karena Metodologi Agile); CodeIgniter (lift 39,8, karena PHP, JavaScript, Pengembangan Perangkat Lunak). |

<a id="peran-qa-engineer"></a>

### 5.19 QA Engineer

*Irisan Rekayasa PL & Enterprise (Maulana)*

```powershell
rsbp explain --role "QA Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 51 entri ditetapkan ke QA Engineer: 26 dari judul lowongan, 24 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | QA Engineer membutuhkan domain Quality Assurance → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 7 teknologi eksplisit (disebut bersama peran), misalnya Appium (2), Postman (1), Selenium (1), Mockito (1), Cucumber (1); 10 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Pengujian Perangkat Lunak (19; 37,2%), Penyusunan Test Case (15; 29,4%), Komunikasi (5; 9,8%), Pengujian Otomatis (4; 7,8%), Debugging (3; 5,9%), Dokumentasi Teknis (3; 5,9%), Pemeliharaan Aplikasi (3; 5,9%), Pengembangan Perangkat Lunak (3; 5,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Praktik DevOps (lift 121,6, karena Pengujian Otomatis, Pengembangan Perangkat Lunak, Komunikasi); Jest (lift 63,9, karena Pengujian Perangkat Lunak); Troubleshooting (lift 28,9, karena Debugging, Dokumentasi Teknis, Pengujian Perangkat Lunak); Postman (lift 28,3, karena Pengujian Perangkat Lunak, Pengembangan Perangkat Lunak); Code Review (lift 26,9, karena Pengujian Perangkat Lunak, Debugging, Pengembangan Perangkat Lunak). |

<a id="peran-security-engineer"></a>

### 5.20 Security Engineer

*Irisan Infrastruktur & Keamanan (Hisyam)*

```powershell
rsbp explain --role "Security Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 59 entri ditetapkan ke Security Engineer: 39 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | Security Engineer membutuhkan domain Cybersecurity → Infrastructure & Operations; Networking & System Administration → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 4 teknologi eksplisit (disebut bersama peran), misalnya SIEM (4), Firewall (2), ISO 27001 (1), Splunk (1); 24 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Keamanan Informasi (24; 40,7%), Analisis Data (10; 17,0%), Deployment Aplikasi (4; 6,8%), Code Review (3; 5,1%), Kecerdasan Buatan (3; 5,1%), Manajemen Basis Data (3; 5,1%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Firewall (lift 43,2, karena Keamanan Informasi); Arsitektur Microservices (lift 35,1, karena Code Review, Manajemen Basis Data, Deployment Aplikasi); Unit Testing (lift 30,4, karena Code Review, Deployment Aplikasi, Keamanan Informasi); Jenkins (lift 24,5, karena Keamanan Informasi, Deployment Aplikasi); Optimasi Performa Aplikasi (lift 24,0, karena Keamanan Informasi, Code Review, Manajemen Basis Data). |

<a id="peran-software-engineer"></a>

### 5.21 Software Engineer

*Irisan Rekayasa PL & Enterprise (Maulana)*

```powershell
rsbp explain --role "Software Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 912 entri ditetapkan ke Software Engineer: 887 dari judul lowongan, 25 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Software Engineer membutuhkan domain Backend → Software Development; Database → Data & AI; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 59 teknologi eksplisit (disebut bersama peran), misalnya JavaScript (100), Java (80), SQL (65), PHP (65), C# (56); 30 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 15 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (186; 20,4%), Komunikasi (87; 9,5%), Kerja Sama Tim (55; 6,0%), Pemecahan Masalah (47; 5,1%), Pemrograman Berorientasi Objek (46; 5,0%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: C (lift 312,5, karena C++, C#, Python); AJAX (lift 298,5, karena jQuery, Perancangan API, Pemrograman Berorientasi Objek); CodeIgniter (lift 259,1, karena jQuery, Laravel, PHP); JSON (lift 249,9, karena Perancangan API, jQuery, REST API); Bootstrap (lift 243,6, karena jQuery, CSS, HTML). |

<a id="peran-ui-ux-designer"></a>

### 5.22 UI/UX Designer

*Irisan Web & Desain (Andie)*

```powershell
rsbp explain --role "UI/UX Designer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 76 entri ditetapkan ke UI/UX Designer: 44 dari judul lowongan, 30 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | UI/UX Designer membutuhkan domain UI/UX Design → Design. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 6 teknologi eksplisit (disebut bersama peran), misalnya Adobe Photoshop (22), Figma (13), Adobe Illustrator (11), Sketch (6), Adobe XD (4); 2 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Perancangan UI/UX (37; 48,7%), Kerja Sama Tim (7; 9,2%), Komunikasi (6; 7,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Canva (lift 194,2, karena Adobe Photoshop); WordPress (lift 41,7, karena Adobe Photoshop, Perancangan UI/UX, Komunikasi); Riset Pengguna (lift 25,7, karena Perancangan UI/UX); Microsoft Office (lift 25,6, karena Figma, Kerja Sama Tim, Komunikasi); JavaScript (lift 20,0, karena Sketch, Adobe Photoshop, Perancangan UI/UX). |

<a id="peran-web-developer"></a>

### 5.23 Web Developer

*Irisan Web & Desain (Andie)*

```powershell
rsbp explain --role "Web Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 337 entri ditetapkan ke Web Developer: 335 dari judul lowongan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Web Developer membutuhkan domain Backend → Software Development; Frontend → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 31 teknologi eksplisit (disebut bersama peran), misalnya CSS (63), HTML (51), WordPress (30), Laravel (27), React (25); 35 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 8 dan proporsi ≥ 5,0%): Pemrograman Web (62; 18,4%), Pengembangan Perangkat Lunak (32; 9,5%), Pengembangan Frontend (24; 7,1%), Perancangan UI/UX (23; 6,8%), Komunikasi (22; 6,5%), Kerja Sama Tim (21; 6,2%), Pengembangan Backend (19; 5,6%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: AJAX (lift 277,6, karena jQuery, Pemrograman Berorientasi Objek, Laravel); Bootstrap (lift 275,7, karena jQuery, CSS, HTML); CodeIgniter (lift 245,0, karena jQuery, Laravel, PHP); Sass (lift 225,6, karena Desain Responsif, CSS, Vue.js); JSON (lift 190,0, karena jQuery, REST API, Pemrograman Berorientasi Objek). |


## 6. Contoh penjelasan satu entitas

Tambahkan `--entity` untuk menanyakan satu skill atau teknologi. Contoh berikut mewakili setiap jenis
kesimpulan yang bisa muncul.

| No | Anggota (irisan) | Peran | Entitas | Jenis kesimpulan |
|---|---|---|---|
| 1 | Agil (Data & Bisnis) | Data Analyst | Debugging | [Kesimpulan negatif (mengapa bukan)](#contoh-1) |
| 2 | Andie (Web & Desain) | Backend Developer | Laravel | [Teknologi eksplisit dengan rantai ISA](#contoh-2) |
| 3 | Pradipta (Data Engineering & AI) | Data Engineer | SQL | [Teknologi eksplisit](#contoh-3) |
| 4 | Hisyam (Infrastruktur & Keamanan) | Cloud Engineer | Git | [Teknologi kandidat (bukan kebutuhan pasti)](#contoh-4) |
| 5 | Maulana (Rekayasa PL & Enterprise) | QA Engineer | Pengujian Perangkat Lunak | [Skill inti terhadap ambang](#contoh-5) |

<a id="contoh-1"></a>

### 6.1 Mengapa Debugging (Skill) terkait peran Data Analyst?

*Agil (Data & Bisnis): Kesimpulan negatif (mengapa bukan)*

```powershell
rsbp explain --role "Data Analyst" --entity "Debugging" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 1812 entri ditetapkan ke Data Analyst: 1704 dari judul lowongan, 106 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Debugging adalah bagian (PART_OF) dari domain Software Development; rantainya: Debugging → Software Development |
| R3 Skill inti | ✗ tidak | Debugging bukan skill inti Data Analyst: frekuensi 0 < 21 dan proporsi 0,0% < 5,0%. |
| R4 Skill pelengkap | ✗ tidak | Debugging tidak masuk 10 pelengkap teratas Data Analyst: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

**Justifikasi.**

Tidak ada kalimat (di luar split test) yang menyebut Debugging pada entri Data Analyst.
Justifikasinya adalah rantai taksonomi dan angka di tabel, dan itulah sebabnya kesimpulannya negatif
atau hanya berstatus kandidat.

<a id="contoh-2"></a>

### 6.2 Mengapa Laravel (Technology) terkait peran Backend Developer?

*Andie (Web & Desain): Teknologi eksplisit dengan rantai ISA*

```powershell
rsbp explain --role "Backend Developer" --entity "Laravel" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 960 entri ditetapkan ke Backend Developer: 881 dari judul lowongan, 69 dari domain dominan dari entitas yang ditemukan, 10 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Laravel diwarisi ke domain lewat rantai ISA: Laravel → Backend Framework → Backend → Software Development |
| R2 Teknologi implisit | ✓ ya | Laravel berada di bawah domain Backend yang dibutuhkan Backend Developer (Laravel → Backend Framework → Backend) DAN disebut bersama peran ini di 61 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ tidak | Laravel sudah menjadi kebutuhan kuat Backend Developer (frekuensi 61), jadi bukan pelengkap. |

**Justifikasi.**

- `MEN-S0093` (mendeley, korpus primer): “Pengembangan API **Lavarel**”
- `MEN-S0158` (mendeley, korpus primer): “Membangun mengembangkan aplikasi menggunakan **Laravel**”

<a id="contoh-3"></a>

### 6.3 Mengapa SQL (Technology) terkait peran Data Engineer?

*Pradipta (Data Engineering & AI): Teknologi eksplisit*

```powershell
rsbp explain --role "Data Engineer" --entity "SQL" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 1002 entri ditetapkan ke Data Engineer: 980 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | SQL diwarisi ke domain lewat rantai ISA: SQL → Query Language → Database → Data & AI |
| R2 Teknologi implisit | ✓ ya | SQL berada di bawah domain Database yang dibutuhkan Data Engineer (SQL → Query Language → Database) DAN disebut bersama peran ini di 89 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ tidak | SQL sudah menjadi kebutuhan kuat Data Engineer (frekuensi 89), jadi bukan pelengkap. |

**Justifikasi.**

- `GLI-00577c1c-T` (glints, korpus tambahan): “['Data Engineering', 'Hadoop', '**SQL**', 'Python']”
- `GLI-043caae8-T` (glints, korpus tambahan): “['Phyton', 'ETL', 'spreadsheet', '**SQL**']”

<a id="contoh-4"></a>

### 6.4 Mengapa Git (Technology) terkait peran Cloud Engineer?

*Hisyam (Infrastruktur & Keamanan): Teknologi kandidat (bukan kebutuhan pasti)*

```powershell
rsbp explain --role "Cloud Engineer" --entity "Git" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 17 entri ditetapkan ke Cloud Engineer: 13 dari judul lowongan, 4 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | Git diwarisi ke domain lewat rantai ISA: Git → Version Control → DevOps → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ ya | Git hanya disimpulkan dari taksonomi (Git → Version Control → DevOps): domainnya dibutuhkan Cloud Engineer, tetapi Git tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ tidak | Git tidak masuk 10 pelengkap teratas Cloud Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau jumlah lift-nya kalah. |

**Justifikasi.**

Tidak ada kalimat (di luar split test) yang menyebut Git pada entri Cloud Engineer.
Justifikasinya adalah rantai taksonomi dan angka di tabel, dan itulah sebabnya kesimpulannya negatif
atau hanya berstatus kandidat.

<a id="contoh-5"></a>

### 6.5 Mengapa Pengujian Perangkat Lunak (Skill) terkait peran QA Engineer?

*Maulana (Rekayasa PL & Enterprise): Skill inti terhadap ambang*

```powershell
rsbp explain --role "QA Engineer" --entity "Pengujian Perangkat Lunak" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 51 entri ditetapkan ke QA Engineer: 26 dari judul lowongan, 24 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Pengujian Perangkat Lunak adalah bagian (PART_OF) dari domain Quality Assurance; rantainya: Pengujian Perangkat Lunak → Quality Assurance → Software Development |
| R3 Skill inti | ✓ ya | Pengujian Perangkat Lunak muncul di 19 dari 51 entri QA Engineer (37,3%), memenuhi ambang frekuensi ≥ 3 dan proporsi ≥ 5,0%, sehingga menjadi skill inti. |
| R4 Skill pelengkap | ✗ tidak | Pengujian Perangkat Lunak sudah menjadi kebutuhan kuat QA Engineer (frekuensi 19), jadi bukan pelengkap. |

**Justifikasi.**

- `MEN-S0129` (mendeley, korpus primer): “**Melakukan testing** and membuat dokumentasi teknis”
- `MEN-S0402` (mendeley, korpus primer): “**Melakukan Pengujian** Pada Perangkat BTS Untuk Kesalahan Teknis”

## 7. Hubungan dengan Neo4j

- **Penalarannya ada di Neo4j.** Rantai ISA/PART_OF, status eksplisit/kandidat, frekuensi, proporsi,
  dan peringkat pelengkap bisa diminta dengan kueri `jelaskan_*` di `cypher/50-penjelasan.cypher`.
  Cara memasukkannya ke Neo4j Browser ada di [kueri-penjelasan-neo4j.md](kueri-penjelasan-neo4j.md).
- **Kalimat bukti tidak ada di Neo4j.** Database hanya memuat empat label (JobRole, Domain, Skill,
  Technology), dan kalimat asli tetap dibaca dari `evidence.csv`. Metode penetapan peran (R5) juga
  hanya ada di `entry_predictions.csv`.
- **Hasil penjelasan tidak disimpan sebagai simpul/relasi.** Inferensi dihitung saat kueri supaya
  kesimpulan (termasuk kandidat) tidak tercampur dengan bukti eksplisit.
- Kesesuaian keduanya bisa diperiksa dengan `python scripts\cek_kueri_penjelasan.py` (Neo4j harus menyala).
  Hasil terakhir: 23 peran, 286 pasangan, 0 beda.

## 8. Masalah umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| `Peran 'Data Analis' tidak ada di basis pengetahuan. Mungkin maksudnya: Data Analyst, Data Scientist, Data Annotator.` | Nama peran salah eja atau bukan nama baku. | Pakai nama dari [daftar peran](#5-ringkasan-semua-peran); sistem menyarankan nama terdekat. |
| `Entitas 'Larvel' tidak ada di basis pengetahuan. Mungkin maksudnya: Laravel, Maven, VMware.` | Nama entitas salah eja, atau yang ditulis alias. | Pakai nama baku dari `resource/dictionaries/skill.csv` atau `technology.csv`. |
| `rsbp` tidak dikenali | venv belum aktif. | Jalankan `.\.venv\Scripts\Activate.ps1`, atau `python -m rsbp explain ...`. |
| `FileNotFoundError` untuk `data/processed/...` | Ekstraksi belum dijalankan. | `rsbp preprocess` lalu `rsbp extract`. |
| Angka berbeda dari panduan ini | Kamus atau aturan sudah berubah setelah 11 Des. | Wajar setelah perubahan; jalankan ulang `rsbp extract` dan pakai angka terbaru di laporan. |
| Kalimat bukti kosong padahal entitas sering muncul | Semua kalimatnya ada di split test, atau entrinya ditetapkan ke peran lain. | Jangan pakai `--include-test` untuk laporan; cek peran entri di `entry_predictions.csv`. |

---

*Dibuat dari keluaran `rsbp explain` pada basis pengetahuan saat ini (23 peran). Contoh di
dokumen Word `Contoh-Hasil-Explain-FP-RSBP.docx` identik dengan bagian yang sama di sini.*

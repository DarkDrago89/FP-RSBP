# Panduan `rsbp explain`: explanation & justification

> Panduan memakai perintah `rsbp explain` untuk menjawab *mengapa* sistem menyimpulkan sebuah
> kebutuhan peran, lengkap dengan penjelasan semua peran dan contoh per entitas. Versi Word (contoh):
> `Contoh-Hasil-Explain-FP-RSBP.docx`. Penjelasan yang sama di Neo4j Browser ada di
> [kueri-penjelasan-neo4j.md](kueri-penjelasan-neo4j.md).

Data: basis pengetahuan per 11 Desember 2026 (23 JobRole, 89 Skill, 287 Technology). Semua contoh
di bawah adalah keluaran asli perintah, bukan ketikan manual.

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

| Aturan | Pertanyaan yang dijawab |
|---|---|
| R1 Pewarisan domain | Domain apa yang dibutuhkan, dan lewat rantai ISA/PART_OF apa entitas sampai ke domain itu? |
| R2 Teknologi implisit | Apakah teknologi ini **eksplisit** (disebut bersama peran) atau hanya **kandidat** dari taksonomi? |
| R3 Skill inti | Apakah skill ini **inti**: frekuensi dan proporsinya melewati ambang peran? |
| R4 Skill pelengkap | Apakah entitas ini **pelengkap** yang sering muncul bersama kebutuhan kuat peran? |
| R5 Penetapan JobRole | Bagaimana entri lowongan ditetapkan ke peran ini (judul, sebutan di kalimat, domain dominan)? |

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
- Di bagian justifikasi, kata yang **ditebalkan** (`[[...]]` pada keluaran teks) adalah penyebutan yang dikenali
  sistem pada kalimat asli. Kalimat korpus primer didahulukan, dan kalimat split test tidak ditampilkan.
- Salah eja di kalimat asli tetap dikenali lewat alias kamus (contoh: *Lavarel* → Laravel).

## 5. Ringkasan semua peran

Ke-23 peran di basis pengetahuan, diurutkan menurut abjad. Klik nama peran untuk penjelasan
lengkapnya. *Ambang R3* adalah frekuensi minimal dan proporsi minimal agar sebuah skill disebut inti.

| Peran | Entri | Domain | Teknologi eksplisit / kandidat | Ambang R3 | Skill inti | Pelengkap teratas |
|---|---:|---|:---:|---|---:|---|
| [AI/ML Engineer](#peran-ai-ml-engineer) | 618 | Machine Learning & AI, Programming Language | 29 / 21 | ≥ 12; ≥ 5% | 8 | SQL |
| [Backend Developer](#peran-backend-developer) | 964 | Backend, Database, Programming Language | 63 / 26 | ≥ 26; ≥ 5% | 5 | React |
| [Business Analyst](#peran-business-analyst) | 76 | Business Analysis, Project Management | 1 / 8 | ≥ 6; ≥ 5% | 11 | Pengembangan Perangkat Lunak |
| [Cloud Engineer](#peran-cloud-engineer) | 21 | Cloud Computing, DevOps | 6 / 28 | ≥ 3; ≥ 5% | 3 | Pengembangan Perangkat Lunak |
| [Data Analyst](#peran-data-analyst) | 1805 | Data Analytics, Database | 23 / 13 | ≥ 20; ≥ 5% | 6 | Pengembangan Perangkat Lunak |
| [Data Annotator](#peran-data-annotator) | 16 | Machine Learning & AI | 0 / 23 | ≥ 6; ≥ 5% | 2 | Machine Learning |
| [Data Engineer](#peran-data-engineer) | 984 | Cloud Computing, Data Engineering, Database | 35 / 11 | ≥ 21; ≥ 5% | 6 | JavaScript |
| [Data Scientist](#peran-data-scientist) | 783 | Data Analytics, Machine Learning & AI | 17 / 26 | ≥ 14; ≥ 5% | 6 | Microsoft Excel |
| [Database Administrator](#peran-database-administrator) | 60 | Database | 9 / 7 | ≥ 3; ≥ 5% | 4 | Pengembangan Perangkat Lunak |
| [DevOps Engineer](#peran-devops-engineer) | 60 | Cloud Computing, DevOps | 12 / 22 | ≥ 3; ≥ 5% | 13 | Analisis Data |
| [ERP Developer](#peran-erp-developer) | 171 | Backend, Enterprise Systems | 12 / 41 | ≥ 5; ≥ 5% | 4 | Java |
| [Frontend Developer](#peran-frontend-developer) | 504 | Frontend, Programming Language, UI/UX Design | 32 / 23 | ≥ 9; ≥ 5% | 5 | SQL |
| [Full Stack Developer](#peran-full-stack-developer) | 422 | Backend, Database, Frontend | 46 / 36 | ≥ 9; ≥ 5% | 6 | Analisis Data |
| [IT Consultant](#peran-it-consultant) | 215 | Business Analysis, Enterprise Systems | 2 / 5 | ≥ 4; ≥ 5% | 7 | Python |
| [IT Support Specialist](#peran-it-support-specialist) | 85 | IT Support, Networking & System Administration | 3 / 16 | ≥ 3; ≥ 5% | 4 | JavaScript |
| [Mobile Developer](#peran-mobile-developer) | 401 | Mobile Development, Programming Language | 22 / 15 | ≥ 9; ≥ 5% | 2 | PHP |
| [Network & System Administrator](#peran-network-system-administrator) | 58 | Networking & System Administration | 11 / 8 | ≥ 3; ≥ 5% | 8 | Pemecahan Masalah |
| [Project Manager](#peran-project-manager) | 70 | Business Analysis, Project Management | 2 / 7 | ≥ 5; ≥ 5% | 8 | CSS |
| [QA Engineer](#peran-qa-engineer) | 51 | Quality Assurance | 7 / 10 | ≥ 3; ≥ 5% | 8 | Python |
| [Security Engineer](#peran-security-engineer) | 59 | Cybersecurity, Networking & System Administration | 4 / 24 | ≥ 3; ≥ 5% | 6 | SQL |
| [Software Engineer](#peran-software-engineer) | 894 | Backend, Database, Programming Language | 59 / 30 | ≥ 14; ≥ 5% | 4 | Analisis Data |
| [UI/UX Designer](#peran-ui-ux-designer) | 76 | UI/UX Design | 6 / 2 | ≥ 3; ≥ 5% | 3 | Pengembangan Perangkat Lunak |
| [Web Developer](#peran-web-developer) | 337 | Backend, Frontend | 31 / 35 | ≥ 8; ≥ 5% | 7 | Analisis Data |

<a id="peran-ai-ml-engineer"></a>

### 5.1 AI/ML Engineer

```powershell
rsbp explain --role "AI/ML Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 618 entri ditetapkan ke AI/ML Engineer: 517 dari judul lowongan, 100 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | AI/ML Engineer membutuhkan domain Machine Learning & AI → Data & AI; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 29 teknologi eksplisit (disebut bersama peran), misalnya Python (45), PyTorch (31), TensorFlow (30), Scikit-learn (18), Keras (11); 21 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 12 dan proporsi ≥ 5,0%): Kecerdasan Buatan (232; 37,5%), Machine Learning (117; 18,9%), Kerja Sama Tim (52; 8,4%), Computer Vision (50; 8,1%), Deployment Aplikasi (42; 6,8%), Analisis Data (34; 5,5%), Generative AI (34; 5,5%), Komunikasi (33; 5,3%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: SQL (skor 755, karena AWS, Analisis Data, Data Mining); Berpikir Analitis (skor 535, karena AWS, Analisis Data, Data Mining); Java (skor 400, karena AWS, Analisis Data, Computer Vision); JavaScript (skor 362, karena AWS, Analisis Data, Deployment Aplikasi); Pengembangan Backend (skor 318, karena AWS, Analisis Data, Deployment Aplikasi). |

<a id="peran-backend-developer"></a>

### 5.2 Backend Developer

```powershell
rsbp explain --role "Backend Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 964 entri ditetapkan ke Backend Developer: 881 dari judul lowongan, 73 dari domain dominan dari entitas yang ditemukan, 10 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Backend Developer membutuhkan domain Backend → Software Development; Database → Data & AI; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 63 teknologi eksplisit (disebut bersama peran), misalnya Java (130), .NET (89), JavaScript (87), SQL (86), PHP (78); 26 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 26 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (198; 20,5%), Pengembangan Backend (155; 16,1%), Komunikasi (59; 6,1%), Pemrograman Berorientasi Objek (56; 5,8%), Manajemen Basis Data (50; 5,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: React (skor 856, karena .NET, AWS, Analisis Kebutuhan); Pengembangan Frontend (skor 730, karena .NET, AWS, Analisis Kebutuhan); Analisis Data (skor 708, karena AWS, Analisis Kebutuhan, Bahasa Inggris); jQuery (skor 445, karena .NET, AWS, Bahasa Inggris); Angular (skor 422, karena .NET, AWS, Analisis Kebutuhan). |

<a id="peran-business-analyst"></a>

### 5.3 Business Analyst

```powershell
rsbp explain --role "Business Analyst" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 76 entri ditetapkan ke Business Analyst: 54 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Business Analyst membutuhkan domain Business Analysis → Business & Management; Project Management → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 1 teknologi eksplisit (disebut bersama peran), misalnya Jira (4); 8 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 6 dan proporsi ≥ 5,0%): Analisis Bisnis (20; 26,3%), Analisis Kebutuhan (19; 25,0%), Analisis Proses Bisnis (11; 14,5%), Komunikasi (11; 14,5%), Kerja Sama Tim (8; 10,5%), Manajemen Proyek (7; 9,2%), Metodologi Agile (7; 9,2%), Analisis Data (6; 7,9%), Bahasa Inggris (6; 7,9%), Pemodelan Sistem (6; 7,9%), Sistem ERP (6; 7,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Pengembangan Perangkat Lunak (skor 474, karena Analisis Data, Analisis Kebutuhan, Analisis Proses Bisnis); Python (skor 401, karena Analisis Data, Analisis Kebutuhan, Analisis Proses Bisnis); Berpikir Analitis (skor 324, karena Analisis Data, Analisis Kebutuhan, Analisis Proses Bisnis); Pemecahan Masalah (skor 307, karena Analisis Data, Analisis Kebutuhan, Analisis Proses Bisnis); Statistika (skor 285, karena Analisis Bisnis, Analisis Data, Analisis Kebutuhan). |

<a id="peran-cloud-engineer"></a>

### 5.4 Cloud Engineer

```powershell
rsbp explain --role "Cloud Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 21 entri ditetapkan ke Cloud Engineer: 13 dari judul lowongan, 8 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | Cloud Engineer membutuhkan domain Cloud Computing → Infrastructure & Operations; DevOps → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 6 teknologi eksplisit (disebut bersama peran), misalnya AWS (6), Microsoft Azure (5), Google Cloud Platform (4), Kubernetes (2), Grafana (1); 28 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Komputasi Awan (7; 33,3%), Komunikasi (6; 28,6%), Bahasa Inggris (3; 14,3%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Pengembangan Perangkat Lunak (skor 207, karena AWS, Bahasa Inggris, Google Cloud Platform); Kerja Sama Tim (skor 192, karena AWS, Bahasa Inggris, Google Cloud Platform); Pemecahan Masalah (skor 155, karena AWS, Bahasa Inggris, Google Cloud Platform); Analisis Data (skor 142, karena AWS, Bahasa Inggris, Google Cloud Platform); Python (skor 140, karena AWS, Bahasa Inggris, Google Cloud Platform). |

<a id="peran-data-analyst"></a>

### 5.5 Data Analyst

```powershell
rsbp explain --role "Data Analyst" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 1805 entri ditetapkan ke Data Analyst: 1681 dari judul lowongan, 121 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Data Analyst membutuhkan domain Data Analytics → Data & AI; Database → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 23 teknologi eksplisit (disebut bersama peran), misalnya Microsoft Excel (150), SQL (142), Power BI (88), Tableau (76), Looker Studio (22); 13 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 20 dan proporsi ≥ 5,0%): Analisis Data (472; 26,2%), Statistika (190; 10,5%), Komunikasi (146; 8,1%), Pelaporan Data (142; 7,9%), Visualisasi Data (127; 7,0%), Kerja Sama Tim (124; 6,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Pengembangan Perangkat Lunak (skor 873, karena Analisis Data, Bahasa Inggris, Berpikir Analitis); JavaScript (skor 373, karena Analisis Data, Bahasa Inggris, Berpikir Analitis); Java (skor 338, karena Analisis Data, Bahasa Inggris, Berpikir Analitis); Machine Learning (skor 293, karena Analisis Data, Berpikir Analitis, ETL & Pipeline Data); MySQL (skor 270, karena Analisis Data, Bahasa Inggris, Berpikir Analitis). |

<a id="peran-data-annotator"></a>

### 5.6 Data Annotator

```powershell
rsbp explain --role "Data Annotator" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 16 entri ditetapkan ke Data Annotator: 16 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | Data Annotator membutuhkan domain Machine Learning & AI → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 0 teknologi eksplisit (disebut bersama peran), misalnya ; 23 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 6 dan proporsi ≥ 5,0%): Anotasi Data (6; 37,5%), Kecerdasan Buatan (6; 37,5%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Machine Learning (skor 68, karena Kecerdasan Buatan); Kerja Sama Tim (skor 38, karena Kecerdasan Buatan); Analisis Data (skor 34, karena Kecerdasan Buatan); Python (skor 31, karena Kecerdasan Buatan); Sains Data (skor 28, karena Kecerdasan Buatan). |

<a id="peran-data-engineer"></a>

### 5.7 Data Engineer

```powershell
rsbp explain --role "Data Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 984 entri ditetapkan ke Data Engineer: 941 dari judul lowongan, 41 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Data Engineer membutuhkan domain Cloud Computing → Infrastructure & Operations; Data Engineering → Data & AI; Database → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 35 teknologi eksplisit (disebut bersama peran), misalnya SQL (89), AWS (38), Apache Spark (34), Google Cloud Platform (30), Hadoop (29); 11 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 21 dan proporsi ≥ 5,0%): ETL & Pipeline Data (164; 16,7%), Analisis Data (100; 10,2%), Rekayasa Data (83; 8,4%), Data Warehousing (74; 7,5%), Kerja Sama Tim (67; 6,8%), Perancangan Basis Data (58; 5,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: JavaScript (skor 597, karena AWS, Analisis Data, Basis Data NoSQL); Statistika (skor 475, karena Analisis Data, Berpikir Analitis, ETL & Pipeline Data); Pengembangan Backend (skor 458, karena AWS, Analisis Data, Basis Data NoSQL); Power BI (skor 421, karena AWS, Analisis Data, Apache Spark); MySQL (skor 413, karena AWS, Analisis Data, Apache Airflow). |

<a id="peran-data-scientist"></a>

### 5.8 Data Scientist

```powershell
rsbp explain --role "Data Scientist" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 783 entri ditetapkan ke Data Scientist: 780 dari judul lowongan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Data Scientist membutuhkan domain Data Analytics → Data & AI; Machine Learning & AI → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 17 teknologi eksplisit (disebut bersama peran), misalnya Power BI (17), Tableau (15), Scikit-learn (12), TensorFlow (11), PyTorch (11); 26 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 14 dan proporsi ≥ 5,0%): Analisis Data (126; 16,1%), Sains Data (86; 11,0%), Statistika (73; 9,3%), Machine Learning (68; 8,7%), Komunikasi (48; 6,1%), Kecerdasan Buatan (40; 5,1%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Microsoft Excel (skor 456, karena Analisis Data, Berpikir Analitis, Kerja Sama Tim); Java (skor 443, karena Analisis Data, Berpikir Analitis, Deployment Aplikasi); JavaScript (skor 436, karena Analisis Data, Berpikir Analitis, Deployment Aplikasi); Manajemen Basis Data (skor 372, karena Analisis Data, Berpikir Analitis, Deployment Aplikasi); Pengembangan Backend (skor 320, karena Analisis Data, Berpikir Analitis, Deployment Aplikasi). |

<a id="peran-database-administrator"></a>

### 5.9 Database Administrator

```powershell
rsbp explain --role "Database Administrator" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 60 entri ditetapkan ke Database Administrator: 48 dari domain dominan dari entitas yang ditemukan, 10 dari judul lowongan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Database Administrator membutuhkan domain Database → Data & AI. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 9 teknologi eksplisit (disebut bersama peran), misalnya SQL (17), MySQL (15), PostgreSQL (13), Microsoft SQL Server (9), Oracle Database (5); 7 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Manajemen Basis Data (27; 45,0%), Perancangan Basis Data (7; 11,7%), Basis Data NoSQL (5; 8,3%), Basis Data Relasional (3; 5,0%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Pengembangan Perangkat Lunak (skor 561, karena Basis Data NoSQL, Basis Data Relasional, Manajemen Basis Data); JavaScript (skor 361, karena Basis Data NoSQL, Basis Data Relasional, Manajemen Basis Data); Java (skor 349, karena Basis Data NoSQL, Basis Data Relasional, Manajemen Basis Data); Analisis Data (skor 318, karena Basis Data NoSQL, Basis Data Relasional, Manajemen Basis Data); PHP (skor 297, karena Basis Data NoSQL, Basis Data Relasional, Manajemen Basis Data). |

<a id="peran-devops-engineer"></a>

### 5.10 DevOps Engineer

```powershell
rsbp explain --role "DevOps Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 60 entri ditetapkan ke DevOps Engineer: 37 dari domain dominan dari entitas yang ditemukan, 23 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | DevOps Engineer membutuhkan domain Cloud Computing → Infrastructure & Operations; DevOps → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 12 teknologi eksplisit (disebut bersama peran), misalnya Git (9), Docker (8), AWS (5), Google Cloud Platform (3), Kubernetes (3); 22 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Deployment Aplikasi (11; 18,3%), Monitoring Sistem (11; 18,3%), Pengembangan Perangkat Lunak (10; 16,7%), CI/CD (9; 15,0%), Praktik DevOps (8; 13,3%), Komunikasi (7; 11,7%), Containerization (4; 6,7%), Troubleshooting (4; 6,7%), Dokumentasi Teknis (3; 5,0%), Keamanan Informasi (3; 5,0%), Kerja Sama Tim (3; 5,0%), Pemecahan Masalah (3; 5,0%), Pengujian Otomatis (3; 5,0%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Analisis Data (skor 566, karena AWS, CI/CD, Deployment Aplikasi); JavaScript (skor 523, karena AWS, CI/CD, Deployment Aplikasi); Java (skor 497, karena AWS, CI/CD, Containerization); Berpikir Analitis (skor 488, karena AWS, CI/CD, Deployment Aplikasi); Pengembangan Backend (skor 355, karena AWS, Containerization, Deployment Aplikasi). |

<a id="peran-erp-developer"></a>

### 5.11 ERP Developer

```powershell
rsbp explain --role "ERP Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 171 entri ditetapkan ke ERP Developer: 162 dari judul lowongan, 9 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | ERP Developer membutuhkan domain Backend → Software Development; Enterprise Systems → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 12 teknologi eksplisit (disebut bersama peran), misalnya Odoo (17), Salesforce (16), SAP (7), ABAP (6), Laravel (4); 41 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 5 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (21; 12,3%), Sistem ERP (19; 11,1%), Komunikasi (12; 7,0%), Optimasi Performa Aplikasi (9; 5,3%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Java (skor 691, karena Analisis Data, Analisis Kebutuhan, Bahasa Inggris); MySQL (skor 676, karena Analisis Data, Analisis Kebutuhan, Bahasa Inggris); Pemecahan Masalah (skor 644, karena Analisis Data, Analisis Kebutuhan, Bahasa Inggris); Pengembangan Backend (skor 497, karena Analisis Data, Analisis Kebutuhan, Bahasa Inggris); React (skor 493, karena Analisis Data, Analisis Kebutuhan, Bahasa Inggris). |

<a id="peran-frontend-developer"></a>

### 5.12 Frontend Developer

```powershell
rsbp explain --role "Frontend Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 504 entri ditetapkan ke Frontend Developer: 437 dari judul lowongan, 64 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Frontend Developer membutuhkan domain Frontend → Software Development; Programming Language → Software Development; UI/UX Design → Design. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 32 teknologi eksplisit (disebut bersama peran), misalnya JavaScript (126), React (116), HTML (114), CSS (113), Angular (43); 23 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 9 dan proporsi ≥ 5,0%): Pengembangan Frontend (95; 18,9%), Pengembangan Perangkat Lunak (41; 8,1%), Perancangan UI/UX (41; 8,1%), Pemrograman Web (36; 7,1%), Desain Responsif (26; 5,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: SQL (skor 989, karena Angular, Bahasa Inggris, Berpikir Analitis); Python (skor 823, karena Angular, Bahasa Inggris, Berpikir Analitis); Laravel (skor 622, karena Angular, Bahasa Inggris, Berpikir Analitis); Manajemen Basis Data (skor 537, karena Angular, Bahasa Inggris, Berpikir Analitis); Analisis Data (skor 456, karena Bahasa Inggris, Berpikir Analitis, CSS). |

<a id="peran-full-stack-developer"></a>

### 5.13 Full Stack Developer

```powershell
rsbp explain --role "Full Stack Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 422 entri ditetapkan ke Full Stack Developer: 420 dari judul lowongan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Full Stack Developer membutuhkan domain Backend → Software Development; Database → Data & AI; Frontend → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 46 teknologi eksplisit (disebut bersama peran), misalnya HTML (52), CSS (46), React (42), MySQL (41), Laravel (33); 36 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 9 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (83; 19,7%), Pengembangan Frontend (62; 14,7%), Pengembangan Backend (58; 13,7%), Komunikasi (40; 9,5%), Pengembangan Full Stack (40; 9,5%), Pemrograman Web (25; 5,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Analisis Data (skor 679, karena Bahasa Inggris, Basis Data NoSQL, Berpikir Analitis); Metodologi Agile (skor 450, karena .NET, Android, Angular); Perancangan API (skor 418, karena .NET, Android, Bahasa Inggris); Perancangan UI/UX (skor 402, karena Android, Angular, Bahasa Inggris); Inisiatif dan Kemandirian (skor 331, karena .NET, Android, Bahasa Inggris). |

<a id="peran-it-consultant"></a>

### 5.14 IT Consultant

```powershell
rsbp explain --role "IT Consultant" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 215 entri ditetapkan ke IT Consultant: 215 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | IT Consultant membutuhkan domain Business Analysis → Business & Management; Enterprise Systems → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 2 teknologi eksplisit (disebut bersama peran), misalnya SAP (2), Microsoft Dynamics (1); 5 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 4 dan proporsi ≥ 5,0%): Kecerdasan Buatan (35; 16,3%), Analisis Data (32; 14,9%), Komunikasi (23; 10,7%), Kerja Sama Tim (13; 6,0%), Generative AI (12; 5,6%), Pemecahan Masalah (12; 5,6%), Presentasi (11; 5,1%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Python (skor 905, karena AWS, Analisis Data, Analisis Kebutuhan); HTML (skor 590, karena AWS, Analisis Data, Analisis Kebutuhan); CSS (skor 584, karena AWS, Analisis Data, Analisis Kebutuhan); PHP (skor 483, karena AWS, Analisis Data, Analisis Kebutuhan); Pengembangan Backend (skor 444, karena AWS, Analisis Data, Analisis Kebutuhan). |

<a id="peran-it-support-specialist"></a>

### 5.15 IT Support Specialist

```powershell
rsbp explain --role "IT Support Specialist" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 85 entri ditetapkan ke IT Support Specialist: 75 dari domain dominan dari entitas yang ditemukan, 7 dari sebutan peran di kalimat, 3 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | IT Support Specialist membutuhkan domain IT Support → Infrastructure & Operations; Networking & System Administration → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 3 teknologi eksplisit (disebut bersama peran), misalnya Windows Server (2), Linux (1), Unix (1); 16 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Instalasi Perangkat (47; 55,3%), Troubleshooting (24; 28,2%), Dukungan Teknis (21; 24,7%), Pemeliharaan Aplikasi (10; 11,8%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: JavaScript (skor 625, karena CSS, Debugging, HTML); PHP (skor 340, karena CSS, Debugging, HTML); Pengembangan Perangkat Lunak (skor 294, karena Administrasi Jaringan, CSS, Debugging); React (skor 220, karena CSS, Debugging, HTML); SQL (skor 185, karena CSS, Debugging, HTML). |

<a id="peran-mobile-developer"></a>

### 5.16 Mobile Developer

```powershell
rsbp explain --role "Mobile Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 401 entri ditetapkan ke Mobile Developer: 380 dari judul lowongan, 18 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Mobile Developer membutuhkan domain Mobile Development → Software Development; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 22 teknologi eksplisit (disebut bersama peran), misalnya Android (67), iOS (46), Java (39), Flutter (30), Kotlin (29); 15 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 9 dan proporsi ≥ 5,0%): Pengembangan Aplikasi Mobile (85; 21,2%), Pengembangan Perangkat Lunak (73; 18,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: PHP (skor 893, karena Android, Bahasa Inggris, Berpikir Analitis); SQL (skor 795, karena Android, Bahasa Inggris, Berpikir Analitis); Pengembangan Frontend (skor 713, karena Android, Bahasa Inggris, Berpikir Analitis); Pemecahan Masalah (skor 676, karena Android, Bahasa Inggris, Berpikir Analitis); MySQL (skor 673, karena Android, Bahasa Inggris, Berpikir Analitis). |

<a id="peran-network-system-administrator"></a>

### 5.17 Network & System Administrator

```powershell
rsbp explain --role "Network & System Administrator" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 58 entri ditetapkan ke Network & System Administrator: 40 dari domain dominan dari entitas yang ditemukan, 18 dari judul lowongan. |
| R1 Pewarisan domain | ✓ ya | Network & System Administrator membutuhkan domain Networking & System Administration → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 11 teknologi eksplisit (disebut bersama peran), misalnya Linux (12), LAN/WAN (7), Windows Server (6), Cisco (2), DNS (2); 8 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Administrasi Jaringan (21; 36,2%), Administrasi Server (12; 20,7%), Troubleshooting (9; 15,5%), Komunikasi (8; 13,8%), Pemeliharaan Aplikasi (6; 10,3%), Internet of Things (4; 6,9%), Berpikir Analitis (3; 5,2%), Keamanan Informasi (3; 5,2%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Pemecahan Masalah (skor 284, karena Berpikir Analitis, Keamanan Informasi, Komunikasi); Pengembangan Perangkat Lunak (skor 263, karena Administrasi Jaringan, Administrasi Server, Berpikir Analitis); Kerja Sama Tim (skor 251, karena Berpikir Analitis, Keamanan Informasi, Komunikasi); Analisis Data (skor 173, karena Berpikir Analitis, Internet of Things, Keamanan Informasi); SQL (skor 143, karena Administrasi Server, Berpikir Analitis, Keamanan Informasi). |

<a id="peran-project-manager"></a>

### 5.18 Project Manager

```powershell
rsbp explain --role "Project Manager" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 70 entri ditetapkan ke Project Manager: 53 dari judul lowongan, 14 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Project Manager membutuhkan domain Business Analysis → Business & Management; Project Management → Business & Management. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 2 teknologi eksplisit (disebut bersama peran), misalnya Jira (1), Confluence (1); 7 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 5 dan proporsi ≥ 5,0%): Manajemen Proyek (15; 21,4%), Metodologi Agile (15; 21,4%), Komunikasi (11; 15,7%), Kecerdasan Buatan (7; 10,0%), Pengembangan Perangkat Lunak (7; 10,0%), Kepemimpinan (5; 7,1%), Kerja Sama Tim (5; 7,1%), Pemecahan Masalah (5; 7,1%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: CSS (skor 569, karena JavaScript, Kerja Sama Tim, Komunikasi); HTML (skor 557, karena JavaScript, Kerja Sama Tim, Komunikasi); Python (skor 436, karena JavaScript, Kecerdasan Buatan, Kepemimpinan); Berpikir Analitis (skor 421, karena JavaScript, Kecerdasan Buatan, Kepemimpinan); SQL (skor 410, karena JavaScript, Kecerdasan Buatan, Kepemimpinan). |

<a id="peran-qa-engineer"></a>

### 5.19 QA Engineer

```powershell
rsbp explain --role "QA Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 51 entri ditetapkan ke QA Engineer: 26 dari judul lowongan, 24 dari domain dominan dari entitas yang ditemukan, 1 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | QA Engineer membutuhkan domain Quality Assurance → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 7 teknologi eksplisit (disebut bersama peran), misalnya Appium (2), Postman (1), Selenium (1), Mockito (1), Cucumber (1); 10 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Pengujian Perangkat Lunak (19; 37,2%), Penyusunan Test Case (15; 29,4%), Komunikasi (5; 9,8%), Pengembangan Perangkat Lunak (5; 9,8%), Pengujian Otomatis (4; 7,8%), Debugging (3; 5,9%), Dokumentasi Teknis (3; 5,9%), Pemeliharaan Aplikasi (3; 5,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Python (skor 224, karena Dokumentasi Teknis, Komunikasi, Pengembangan Perangkat Lunak); JavaScript (skor 223, karena Debugging, Dokumentasi Teknis, Komunikasi); Kerja Sama Tim (skor 223, karena Debugging, Dokumentasi Teknis, Komunikasi); Java (skor 214, karena Debugging, Dokumentasi Teknis, Komunikasi); Pemecahan Masalah (skor 209, karena Debugging, Dokumentasi Teknis, Komunikasi). |

<a id="peran-security-engineer"></a>

### 5.20 Security Engineer

```powershell
rsbp explain --role "Security Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 59 entri ditetapkan ke Security Engineer: 39 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | Security Engineer membutuhkan domain Cybersecurity → Infrastructure & Operations; Networking & System Administration → Infrastructure & Operations. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 4 teknologi eksplisit (disebut bersama peran), misalnya SIEM (4), Firewall (2), ISO 27001 (1), Splunk (1); 24 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Keamanan Informasi (24; 40,7%), Analisis Data (10; 17,0%), Deployment Aplikasi (4; 6,8%), Code Review (3; 5,1%), Kecerdasan Buatan (3; 5,1%), Manajemen Basis Data (3; 5,1%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: SQL (skor 232, karena Analisis Data, Code Review, Deployment Aplikasi); Pengembangan Perangkat Lunak (skor 221, karena Analisis Data, Code Review, Deployment Aplikasi); Komunikasi (skor 175, karena Analisis Data, Code Review, Deployment Aplikasi); Python (skor 175, karena Analisis Data, Code Review, Deployment Aplikasi); Kerja Sama Tim (skor 172, karena Analisis Data, Code Review, Deployment Aplikasi). |

<a id="peran-software-engineer"></a>

### 5.21 Software Engineer

```powershell
rsbp explain --role "Software Engineer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 894 entri ditetapkan ke Software Engineer: 866 dari judul lowongan, 28 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Software Engineer membutuhkan domain Backend → Software Development; Database → Data & AI; Programming Language → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 59 teknologi eksplisit (disebut bersama peran), misalnya JavaScript (100), Java (80), PHP (65), SQL (64), C# (56); 30 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 14 dan proporsi ≥ 5,0%): Pengembangan Perangkat Lunak (214; 23,9%), Komunikasi (86; 9,6%), Kerja Sama Tim (54; 6,0%), Pemecahan Masalah (47; 5,3%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Analisis Data (skor 798, karena Analisis Kebutuhan, Bahasa Inggris, Basis Data Relasional); Vue.js (skor 429, karena .NET, Angular, C#); Perancangan UI/UX (skor 411, karena Analisis Kebutuhan, Android, Angular); Basis Data NoSQL (skor 347, karena Analisis Kebutuhan, Angular, Bahasa Inggris); TypeScript (skor 343, karena Analisis Kebutuhan, Android, Angular). |

<a id="peran-ui-ux-designer"></a>

### 5.22 UI/UX Designer

```powershell
rsbp explain --role "UI/UX Designer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 76 entri ditetapkan ke UI/UX Designer: 44 dari judul lowongan, 30 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | UI/UX Designer membutuhkan domain UI/UX Design → Design. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 6 teknologi eksplisit (disebut bersama peran), misalnya Adobe Photoshop (22), Figma (13), Adobe Illustrator (11), Sketch (6), Adobe XD (4); 2 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 3 dan proporsi ≥ 5,0%): Perancangan UI/UX (37; 48,7%), Kerja Sama Tim (7; 9,2%), Komunikasi (6; 7,9%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Pengembangan Perangkat Lunak (skor 186, karena Kerja Sama Tim, Komunikasi, Perancangan UI/UX); Pemecahan Masalah (skor 185, karena Kerja Sama Tim, Komunikasi, Perancangan UI/UX); Analisis Data (skor 180, karena Kerja Sama Tim, Komunikasi, Perancangan UI/UX); Berpikir Analitis (skor 166, karena Kerja Sama Tim, Komunikasi, Perancangan UI/UX); JavaScript (skor 137, karena Adobe Photoshop, Figma, Kerja Sama Tim). |

<a id="peran-web-developer"></a>

### 5.23 Web Developer

```powershell
rsbp explain --role "Web Developer" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 337 entri ditetapkan ke Web Developer: 335 dari judul lowongan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Web Developer membutuhkan domain Backend → Software Development; Frontend → Software Development. Semua teknologi di bawah domain ini mewarisi keterkaitan lewat ISA. |
| R2 Teknologi implisit | ✓ ya | 31 teknologi eksplisit (disebut bersama peran), misalnya CSS (63), HTML (51), WordPress (30), Laravel (27), React (25); 35 lainnya hanya kandidat dari taksonomi. |
| R3 Skill inti | ✓ ya | Skill inti (frekuensi ≥ 8 dan proporsi ≥ 5,0%): Pemrograman Web (62; 18,4%), Pengembangan Perangkat Lunak (39; 11,6%), Pengembangan Frontend (24; 7,1%), Perancangan UI/UX (23; 6,8%), Komunikasi (22; 6,5%), Kerja Sama Tim (21; 6,2%), Pengembangan Backend (19; 5,6%). |
| R4 Skill pelengkap | ✓ ya | Pelengkap teratas: Analisis Data (skor 673, karena Bahasa Inggris, Berpikir Analitis, CSS); Metodologi Agile (skor 408, karena .NET, Angular, Bahasa Inggris); Spring Boot (skor 398, karena .NET, Angular, Bahasa Inggris); Perancangan API (skor 374, karena .NET, Bahasa Inggris, Berpikir Analitis); TypeScript (skor 338, karena Angular, Bahasa Inggris, CSS). |


## 6. Contoh penjelasan satu entitas

Tambahkan `--entity` untuk menanyakan satu skill atau teknologi. Contoh berikut mewakili setiap jenis
kesimpulan yang bisa muncul.

| No | Peran | Entitas | Jenis kesimpulan |
|---|---|---|---|
| 1 | Data Analyst | Debugging | [Kesimpulan negatif (mengapa bukan)](#contoh-1) |
| 2 | Backend Developer | Laravel | [Teknologi eksplisit dengan rantai ISA](#contoh-2) |
| 3 | Data Engineer | SQL | [Teknologi eksplisit](#contoh-3) |
| 4 | Cloud Engineer | Git | [Teknologi kandidat (bukan kebutuhan pasti)](#contoh-4) |
| 5 | QA Engineer | Pengujian Perangkat Lunak | [Skill inti terhadap ambang](#contoh-5) |

<a id="contoh-1"></a>

### 6.1 Mengapa Debugging (Skill) terkait peran Data Analyst?

*Kesimpulan negatif (mengapa bukan)*

```powershell
rsbp explain --role "Data Analyst" --entity "Debugging" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 1805 entri ditetapkan ke Data Analyst: 1681 dari judul lowongan, 121 dari domain dominan dari entitas yang ditemukan, 3 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Debugging adalah bagian (PART_OF) dari domain Software Development; rantainya: Debugging → Software Development |
| R3 Skill inti | ✗ tidak | Debugging bukan skill inti Data Analyst: frekuensi 0 < 20 dan proporsi 0,0% < 5,0%. |
| R4 Skill pelengkap | ✗ tidak | Debugging tidak masuk 10 pelengkap teratas Data Analyst: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau kalah skor. |

**Justifikasi.**

Tidak ada kalimat (di luar split test) yang menyebut Debugging pada entri Data Analyst.
Justifikasinya adalah rantai taksonomi dan angka di tabel, dan itulah sebabnya kesimpulannya negatif
atau hanya berstatus kandidat.

<a id="contoh-2"></a>

### 6.2 Mengapa Laravel (Technology) terkait peran Backend Developer?

*Teknologi eksplisit dengan rantai ISA*

```powershell
rsbp explain --role "Backend Developer" --entity "Laravel" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 964 entri ditetapkan ke Backend Developer: 881 dari judul lowongan, 73 dari domain dominan dari entitas yang ditemukan, 10 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | Laravel diwarisi ke domain lewat rantai ISA: Laravel → Backend Framework → Backend → Software Development |
| R2 Teknologi implisit | ✓ ya | Laravel berada di bawah domain Backend yang dibutuhkan Backend Developer (Laravel → Backend Framework → Backend) DAN disebut bersama peran ini di 61 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ tidak | Laravel sudah menjadi kebutuhan kuat Backend Developer (frekuensi 61), jadi bukan pelengkap. |

**Justifikasi.**

- `MEN-S0093` (mendeley, korpus primer): “Pengembangan API **Lavarel**”
- `MEN-S0158` (mendeley, korpus primer): “Membangun mengembangkan aplikasi menggunakan **Laravel**”

<a id="contoh-3"></a>

### 6.3 Mengapa SQL (Technology) terkait peran Data Engineer?

*Teknologi eksplisit*

```powershell
rsbp explain --role "Data Engineer" --entity "SQL" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 984 entri ditetapkan ke Data Engineer: 941 dari judul lowongan, 41 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat. |
| R1 Pewarisan domain | ✓ ya | SQL diwarisi ke domain lewat rantai ISA: SQL → Query Language → Database → Data & AI |
| R2 Teknologi implisit | ✓ ya | SQL berada di bawah domain Database yang dibutuhkan Data Engineer (SQL → Query Language → Database) DAN disebut bersama peran ini di 89 entri, sehingga berstatus eksplisit. |
| R4 Skill pelengkap | ✗ tidak | SQL sudah menjadi kebutuhan kuat Data Engineer (frekuensi 89), jadi bukan pelengkap. |

**Justifikasi.**

- `GLI-00577c1c-T` (glints, korpus tambahan): “['Data Engineering', 'Hadoop', '**SQL**', 'Python']”
- `GLI-043caae8-T` (glints, korpus tambahan): “['Phyton', 'ETL', 'spreadsheet', '**SQL**']”

<a id="contoh-4"></a>

### 6.4 Mengapa Git (Technology) terkait peran Cloud Engineer?

*Teknologi kandidat (bukan kebutuhan pasti)*

```powershell
rsbp explain --role "Cloud Engineer" --entity "Git" --teks
```

| Aturan | Hasil | Penjelasan (bagaimana kesimpulan dicapai) |
|---|:---:|---|
| R5 Penetapan JobRole | ✓ ya | 21 entri ditetapkan ke Cloud Engineer: 13 dari judul lowongan, 8 dari domain dominan dari entitas yang ditemukan. |
| R1 Pewarisan domain | ✓ ya | Git diwarisi ke domain lewat rantai ISA: Git → Version Control → DevOps → Infrastructure & Operations |
| R2 Teknologi implisit | ✓ ya | Git hanya disimpulkan dari taksonomi (Git → Version Control → DevOps): domainnya dibutuhkan Cloud Engineer, tetapi Git tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti. |
| R4 Skill pelengkap | ✗ tidak | Git tidak masuk 10 pelengkap teratas Cloud Engineer: bobot co-occurrence-nya dengan kebutuhan kuat peran ini kurang dari 3 atau kalah skor. |

**Justifikasi.**

Tidak ada kalimat (di luar split test) yang menyebut Git pada entri Cloud Engineer.
Justifikasinya adalah rantai taksonomi dan angka di tabel, dan itulah sebabnya kesimpulannya negatif
atau hanya berstatus kandidat.

<a id="contoh-5"></a>

### 6.5 Mengapa Pengujian Perangkat Lunak (Skill) terkait peran QA Engineer?

*Skill inti terhadap ambang*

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
  Hasil terakhir: 23 peran, 292 pasangan, 0 beda.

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

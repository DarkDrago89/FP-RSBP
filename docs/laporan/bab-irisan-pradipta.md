# Draf subbab irisan Data Engineering & AI (Pradipta)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/3-pradipta.md](irisan/3-pradipta.md).

## Profil kebutuhan peran irisan Data Engineering & AI

**Data Engineer** ditetapkan pada 1.002 entri (2 di korpus primer): 980 dari judul, 2 dari sebutan di kalimat, dan 20 dari domain dominan. Peran ini membutuhkan domain Cloud Computing, Data Engineering dan Database. Skill intinya (frekuensi ≥ 20 dan proporsi ≥ 5%) adalah ETL & Pipeline Data (163), Analisis Data (93), Rekayasa Data (81), Data Warehousing (72), Kerja Sama Tim (68) dan Perancangan Basis Data (60). Teknologi yang paling sering disebut bersama peran ini: SQL (89), AWS (39), Apache Spark (33), Google Cloud Platform (31) dan Hadoop (29); total 38 teknologi eksplisit dan 11 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Amazon Redshift, Apache Hive dan Kafka.

**Data Scientist** ditetapkan pada 791 entri (0 di korpus primer): 788 dari judul, 3 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Data Analytics dan Machine Learning & AI. Skill intinya (frekuensi ≥ 14 dan proporsi ≥ 5%) adalah Analisis Data (116), Sains Data (86), Statistika (74), Machine Learning (69), Komunikasi (49) dan Kecerdasan Buatan (41). Teknologi yang paling sering disebut bersama peran ini: Power BI (17), Tableau (15), Scikit-learn (12), TensorFlow (11) dan PyTorch (11); total 19 teknologi eksplisit dan 26 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Microsoft Excel, Matplotlib dan Looker Studio.

**AI/ML Engineer** ditetapkan pada 616 entri (5 di korpus primer): 517 dari judul, 1 dari sebutan di kalimat, dan 98 dari domain dominan. Peran ini membutuhkan domain Machine Learning & AI dan Programming Language. Skill intinya (frekuensi ≥ 12 dan proporsi ≥ 5%) adalah Kecerdasan Buatan (230), Machine Learning (116), Kerja Sama Tim (52), Computer Vision (50), Deployment Aplikasi (42), Generative AI (34), Komunikasi (33) dan Analisis Data (31). Teknologi yang paling sering disebut bersama peran ini: Python (46), PyTorch (31), TensorFlow (30), Scikit-learn (18) dan Keras (11); total 30 teknologi eksplisit dan 22 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Keras, OpenAI API dan Apache Spark.

**Database Administrator** ditetapkan pada 54 entri (22 di korpus primer): 10 dari judul, 1 dari sebutan di kalimat, dan 43 dari domain dominan. Peran ini membutuhkan domain Database. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Manajemen Basis Data (26), Perancangan Basis Data (5) dan Basis Data NoSQL (4). Teknologi yang paling sering disebut bersama peran ini: SQL (16), MySQL (15), PostgreSQL (13), Microsoft SQL Server (9) dan Oracle Database (5); total 8 teknologi eksplisit dan 8 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Optimasi Query, Redis dan Jenkins.

*Catatan: peran ini hanya 54 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

## Aturan R5 Penetapan JobRole

**Representasi.** Peran ditetapkan per entri secara berurutan: pola judul lowongan (prioritas peran lalu pola terpanjang), sebutan peran eksplisit di kalimat (harus memuat kata benda peran), domain dominan dari entitas yang ditemukan, dan Unknown bila bukti tidak cukup atau domain dominan seri. Peran adalah hasil aturan, bukan ground truth.

**Alasan desain.** Tinjauan judul Unknown menambah enam pola (mis. `data architect`, `solutions architect`, typo `data analist`). Kasus negatif diuji: judul non-TI seperti "Admin Gudang" dan "Data Protection Officer" tetap Unknown.

**Validasi.** Sebaran metode penetapan untuk 9.710 entri dalam cakupan:

| Metode | Entri | Persen |
|---|---:|---:|
| Judul lowongan | 8.046 | 82,9% |
| Sebutan di kalimat | 69 | 0,7% |
| Domain dominan | 681 | 7,0% |
| Unknown | 914 | 9,4% |

Tes unit `tests/test_extract.py` memeriksa urutan prioritas, pola baru, dan kasus negatif (`test_review_v2_title_patterns`, `test_non_role_titles_give_no_role`). Perubahan v2 menurunkan Unknown dari 980 menjadi 914 tanpa mengubah peran entri split test mana pun.

**Contoh penjelasan.**

- *Apa kebutuhan peran Data Engineer, dan mengapa?* R5 Penetapan JobRole ✓: 1002 entri ditetapkan ke Data Engineer: 980 dari judul lowongan, 20 dari domain dominan dari entitas yang ditemukan, 2 dari sebutan peran di kalimat.
- *Apa kebutuhan peran Database Administrator, dan mengapa?* R5 Penetapan JobRole ✓: 54 entri ditetapkan ke Database Administrator: 43 dari domain dominan dari entitas yang ditemukan, 10 dari judul lowongan, 1 dari sebutan peran di kalimat.

## Validasi: verifikasi label dan analisis galat

Pradipta memverifikasi 57 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 29 galat ekstraksi pada entitas domain atau peran miliknya (10 di split uji). Galat paling sedikit (29) karena domain rekayasa data dan ML jarang muncul di sampel. Penyebab utamanya alias yang belum ada (13), misalnya "Data Operations Engineer" untuk Data Engineer, dan Manajemen Basis Data yang disimpulkan dari SQLite atau PostgreSQL. Rekap seluruh anggota ada di subbab 3.8.

## Tanggung jawab lintas: Pembekuan kamus dan ekstraksi

- Kamus dibekukan setelah perubahan v2 (`scripts/perubahan_kamus_irisan.py`, idempoten). Versi impor Neo4j yang sesuai adalah `75bd87253a232b1d`.
- Cakupan ekstraksi: 31,91% entri tanpa entitas (primer 29,38%), 914 entri Unknown (425 di korpus primer). Urutan baris `edges.csv` deterministik, sehingga data yang sama selalu menghasilkan versi impor yang sama.


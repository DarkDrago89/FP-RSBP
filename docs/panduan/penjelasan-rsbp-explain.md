# Panduan `rsbp explain`: explanation & justification

> Panduan memakai perintah `rsbp explain` untuk menjawab *mengapa* sistem menyimpulkan sebuah
> kebutuhan peran, lengkap dengan contoh hasil nyata (satu per irisan anggota). Versi Word:
> `Contoh-Hasil-Explain-FP-RSBP.docx`. Penjelasan yang sama di Neo4j Browser ada di
> [kueri-penjelasan-neo4j.md](kueri-penjelasan-neo4j.md).

Data: basis pengetahuan per 11 Desember 2026 (23 JobRole, 89 Skill, 287 Technology). Semua contoh
di bawah adalah keluaran asli perintah, bukan ketikan manual.

## Daftar isi

1. [Apa yang dilakukan `rsbp explain`](#1-apa-yang-dilakukan-rsbp-explain)
2. [Persiapan](#2-persiapan)
3. [Cara menjalankan](#3-cara-menjalankan)
4. [Cara membaca hasil](#4-cara-membaca-hasil)
5. [Contoh hasil per irisan anggota](#5-contoh-hasil-per-irisan-anggota)
6. [Hubungan dengan Neo4j](#6-hubungan-dengan-neo4j)
7. [Masalah umum](#7-masalah-umum)
8. [Daftar nama peran](#8-daftar-nama-peran)

## 1. Apa yang dilakukan `rsbp explain`

Perintah ini menjawab dua jenis pertanyaan:

- **Ringkasan peran**: *apa kebutuhan peran X, dan mengapa?* (hanya `--role`).
- **Satu entitas**: *mengapa skill/teknologi Y terkait peran X?* (`--role` dan `--entity`).

Setiap jawaban menunjukkan aturan mana yang dipakai, jalur taksonominya, angka terhadap ambang,
dan kalimat lowongan asli sebagai justifikasi. Logika aturannya sama dengan aturan Cypher di Neo4j
(untuk 23 peran tidak ada perbedaan status teknologi maupun skill inti).

| Aturan | Pertanyaan yang dijawab | Pemilik irisan |
|---|---|---|
| R1 Pewarisan domain | Domain apa yang dibutuhkan, dan lewat rantai ISA/PART_OF apa entitas sampai ke domain itu? | Andie |
| R2 Teknologi implisit | Apakah teknologi ini **eksplisit** (disebut bersama peran) atau hanya **kandidat** dari taksonomi? | Hisyam |
| R3 Skill inti | Apakah skill ini **inti**: frekuensi dan proporsinya melewati ambang peran? | Agil |
| R4 Skill pelengkap | Apakah entitas ini **pelengkap** yang sering muncul bersama kebutuhan kuat peran? | Maulana |
| R5 Penetapan JobRole | Bagaimana entri lowongan ditetapkan ke peran ini (judul, sebutan di kalimat, domain dominan)? | Pradipta |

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
| `--role "<peran>"` | ya | Nama JobRole persis seperti di kamus (lihat [daftar](#8-daftar-nama-peran)). |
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

## 5. Contoh hasil per irisan anggota

| No | Anggota (irisan) | Peran | Jenis contoh |
|---|---|---|---|
| 1 | Agil (Data & Bisnis) | Data Analyst | [Ringkasan kebutuhan peran](#contoh-1) |
| 2 | Agil (Data & Bisnis) | Data Analyst | [Kesimpulan negatif (mengapa bukan)](#contoh-2) |
| 3 | Andie (Web & Desain) | Backend Developer | [Teknologi eksplisit dengan rantai ISA](#contoh-3) |
| 4 | Pradipta (Data Engineering & AI) | Data Engineer | [Teknologi eksplisit](#contoh-4) |
| 5 | Hisyam (Infrastruktur & Keamanan) | Cloud Engineer | [Teknologi kandidat (bukan kebutuhan pasti)](#contoh-5) |
| 6 | Maulana (Rekayasa PL & Enterprise) | QA Engineer | [Skill inti terhadap ambang](#contoh-6) |

<a id="contoh-1"></a>

### 5.1 Apa kebutuhan peran Data Analyst, dan mengapa?

*Agil (Data & Bisnis): Ringkasan kebutuhan peran*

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

**Justifikasi.**

Ringkasan peran tidak menampilkan kalimat per entitas. Tambahkan `--entity` untuk melihat kalimat
bukti satu skill atau teknologi.

<a id="contoh-2"></a>

### 5.2 Mengapa Debugging (Skill) terkait peran Data Analyst?

*Agil (Data & Bisnis): Kesimpulan negatif (mengapa bukan)*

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

<a id="contoh-3"></a>

### 5.3 Mengapa Laravel (Technology) terkait peran Backend Developer?

*Andie (Web & Desain): Teknologi eksplisit dengan rantai ISA*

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

<a id="contoh-4"></a>

### 5.4 Mengapa SQL (Technology) terkait peran Data Engineer?

*Pradipta (Data Engineering & AI): Teknologi eksplisit*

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

<a id="contoh-5"></a>

### 5.5 Mengapa Git (Technology) terkait peran Cloud Engineer?

*Hisyam (Infrastruktur & Keamanan): Teknologi kandidat (bukan kebutuhan pasti)*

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

<a id="contoh-6"></a>

### 5.6 Mengapa Pengujian Perangkat Lunak (Skill) terkait peran QA Engineer?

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

## 6. Hubungan dengan Neo4j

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

## 7. Masalah umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| `Peran 'Data Analis' tidak ada di basis pengetahuan. Mungkin maksudnya: Data Analyst, Data Scientist, Data Annotator.` | Nama peran salah eja atau bukan nama baku. | Pakai nama dari [daftar peran](#8-daftar-nama-peran); sistem menyarankan nama terdekat. |
| `Entitas 'Larvel' tidak ada di basis pengetahuan. Mungkin maksudnya: Laravel, Maven, VMware.` | Nama entitas salah eja, atau yang ditulis alias. | Pakai nama baku dari `resource/dictionaries/skill.csv` atau `technology.csv`. |
| `rsbp` tidak dikenali | venv belum aktif. | Jalankan `.\.venv\Scripts\Activate.ps1`, atau `python -m rsbp explain ...`. |
| `FileNotFoundError` untuk `data/processed/...` | Ekstraksi belum dijalankan. | `rsbp preprocess` lalu `rsbp extract`. |
| Angka berbeda dari panduan ini | Kamus atau aturan sudah berubah setelah 11 Des. | Wajar setelah perubahan; jalankan ulang `rsbp extract` dan pakai angka terbaru di laporan. |
| Kalimat bukti kosong padahal entitas sering muncul | Semua kalimatnya ada di split test, atau entrinya ditetapkan ke peran lain. | Jangan pakai `--include-test` untuk laporan; cek peran entri di `entry_predictions.csv`. |

## 8. Daftar nama peran

`AI/ML Engineer`, `Backend Developer`, `Business Analyst`, `Cloud Engineer`, `Data Analyst`, `Data Annotator`, `Data Engineer`, `Data Scientist`, `Database Administrator`, `DevOps Engineer`, `ERP Developer`, `Frontend Developer`, `Full Stack Developer`, `IT Consultant`, `IT Support Specialist`, `Mobile Developer`, `Network & System Administrator`, `Project Manager`, `QA Engineer`, `Security Engineer`, `Software Engineer`, `UI/UX Designer`, `Web Developer`

---

*Dibuat dari keluaran `rsbp explain` pada basis pengetahuan saat ini; ke-6 contoh identik dengan data
dokumen Word `Contoh-Hasil-Explain-FP-RSBP.docx`.*

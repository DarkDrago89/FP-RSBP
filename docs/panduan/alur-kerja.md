# Alur kerja FP-RSBP sampai tenggat (Senin 14 Des 2026)

Status per **Sabtu 12 Des 2026 malam**:

- Pipeline, Neo4j, inferensi (113/113 kueri uji), jaringan, penjelasan, draf bab, dan panduan
  **sudah selesai** dan sudah di-push di branch `integrasi-pipeline-v2`.
- Yang tersisa hanya langkah yang **wajib dikerjakan manusia**:
  - Anotasi silang. Kelima lembar masih **0/40** terisi.
  - Penilaian kewajaran oleh penilai TI.
  - Analisis galat.
  - Finalisasi laporan.

Semua perintah dijalankan dari folder repo `C:\Users\agill\Documents\Sem_5\RSBP\FP-RSBP` di PowerShell.

```mermaid
flowchart TD
    A[0. Nyalakan Docker + Neo4j] --> B[1. Kirim 5 lembar anotasi + lembar kewajaran]
    B --> C[2. Lembar anotasi kembali<br/>Min 13 Des 12.00]
    C --> D[3. gabung → minggu2.ps1<br/>validasi + kesepakatan + draf]
    D -->|nama tidak baku| D1[Perbaiki bersama anotator] --> D
    D --> E[4. Rapat adjudikasi<br/>anotasi_final.csv]
    E --> F[5. minggu2.ps1 -Final<br/>skor + tabel_bab.md]
    F --> G[6. Analisis galat per anggota<br/>dari errors.csv]
    B --> H[Penilai TI mengisi lembar kewajaran]
    H --> I[7. rekap_kewajaran.py]
    F --> J[8. Isi bagian ISI di bab laporan]
    G --> J
    I --> J
    J --> K[9. Rapat final, catat perlakuan, commit + push<br/>Sen 14 Des]
```

---

## 0. Menyalakan lingkungan (setiap kali mulai kerja)

1. Buka **Docker Desktop** dan tunggu sampai statusnya *running*.
2. Nyalakan Neo4j proyek. Datanya tersimpan di volume Docker, jadi tidak perlu impor ulang:

   ```powershell
   docker compose up -d
   ```

3. Muat password ke shell tanpa mencetaknya, lalu cek koneksi. Hasil yang benar adalah `"connected": true`.

   ```powershell
   $env:NEO4J_PASSWORD = (Get-Content -LiteralPath .env | Where-Object { $_.StartsWith('NEO4J_PASSWORD=') }).Substring(15)
   .\.venv\Scripts\python.exe -m rsbp check-db
   ```

4. Untuk melihat graf, buka `http://localhost:7474` dan isi:
   - URL: `neo4j://localhost:7687`
   - User: `neo4j`
   - Password: isi `.env` di folder `FP-RSBP`, teks setelah `NEO4J_PASSWORD=`

> **Jangan klik Start di Neo4j Desktop.** Port 7687 sudah dipakai container Docker
> `fp-rsbp-neo4j-1`, sehingga instance Desktop gagal dengan pesan *port 7687 is already in use*.
> Kalau ingin memakai Desktop, tambahkan **Remote connection** ke `neo4j://localhost:7687`.

Isi database yang benar: Domain 55, JobRole 23, Skill 90, Technology 294, dan 12.957 relasi. Neo4j
Browser hanya menggambar 300 simpul pertama. Untuk graf besar, tampilkan per lapisan; contoh kuerinya
ada di [kueri-penjelasan-neo4j.md](kueri-penjelasan-neo4j.md).

---

## 1. Kirim lembar (Sabtu 12 Des malam, secepatnya)

### 1a. Lembar anotasi silang → kelima anggota

Kirim setiap anggota lembarnya sendiri, beserta pedomannya:

| Anggota | Lembar | Isi |
|---|---|---|
| Agil | `data/annotation/anotasi_silang/anotasi_Agil.csv` | 40 entri (20 sebagai A, 20 sebagai B) |
| Andie | `data/annotation/anotasi_silang/anotasi_Andie.csv` | 40 entri |
| Pradipta | `data/annotation/anotasi_silang/anotasi_Pradipta.csv` | 40 entri |
| Hisyam | `data/annotation/anotasi_silang/anotasi_Hisyam.csv` | 40 entri |
| Maulana | `data/annotation/anotasi_silang/anotasi_Maulana.csv` | 40 entri |

Lampirkan juga `docs/evaluasi/pedoman-anotasi.md`. Kamus nama baku ada di
`resource/dictionaries/technology.csv` dan `skill.csv` (kolom `name`).

> `docs/evaluasi/pesan-untuk-anotator.md` masih memakai skema lama (Andie = A, Maulana = B).
> Pakai pesan di bawah ini.

Pesan siap kirim:

> Halo semua, untuk evaluasi ekstraksi FP-RSBP setiap orang menganotasi 40 entri
> (`anotasi_<Nama>.csv`, terlampir). Setiap entri dilabeli dua orang secara terpisah, jadi tolong
> kerjakan sendiri dan jangan saling lihat.
> - Isi `gold_technology`, `gold_skill`, dan `gold_role` dengan **nama baku** dari kamus (kolom
>   `name`), pisahkan dengan `;`. Peran hanya diisi kalau disebut jelas; selain itu tulis `Unknown`.
> - Entitas yang benar tetapi tidak ada di kamus ditulis di `catatan` sebagai `BARU: nama`.
> - Jangan buka `entry_predictions.csv` atau `evidence.csv` saat menganotasi.
> - Pedoman: `pedoman-anotasi.md` (±1 halaman). Estimasi 1–1,5 jam.
> - Kirim balik ke Agil paling lambat **Minggu 13 Des pukul 12.00**. Terima kasih!

### 1b. Lembar kewajaran → 1–2 penilai berlatar TI (di luar tim)

1. Salin `data/annotation/kewajaran_isian.csv` (14 butir) menjadi `kewajaran_penilai1.csv`, dan
   `kewajaran_penilai2.csv` bila ada penilai kedua.
2. Kirim satu salinan ke setiap penilai, beserta:
   - `docs/evaluasi/kuesioner-kewajaran.md` (pesan pembuka siap kirim ada di dalamnya);
   - `reports/figures/jaringan_gabungan.png`;
   - `reports/figures/neo4j_S5.png`.
3. Tim **tidak boleh** mengisi atau mengubah penilaian.

> Lembar ini sudah dibangun dari graf beku v2. Jangan menjalankan ulang
> `scripts\buat_lembar_kewajaran.py` setelah lembar terkirim, karena nomor butirnya bisa bergeser.

---

## 2–5. Evaluasi ekstraksi (Minggu 13 Des)

**2. Lembar kembali.** Simpan kelima berkas terisi dengan nama aslinya di
`data\annotation\anotasi_silang\`. Timpa lembar kosong yang ada di sana.

**3. Gabung, lalu jalankan tahap 1** (validasi, kesepakatan, draf final):

```powershell
.\.venv\Scripts\python.exe scripts\anotasi_silang.py gabung
```

```powershell
powershell -ExecutionPolicy Bypass -File scripts\minggu2.ps1
```

- Perintah `gabung` menghasilkan `data\annotation\anotasi_A.csv` dan `anotasi_B.csv`.
- Bila ada nama yang tidak baku, `minggu2.ps1` **berhenti** dan menampilkan saran nama terdekat.
  Perbaiki bersama anotatornya, jangan ditebak sendiri, lalu jalankan ulang kedua perintah.
- Kalau lolos, keluarannya ada tiga:
  - `reports\evaluation\agreement.json`
  - `reports\evaluation\disagreements.csv`
  - `data\annotation\anotasi_final_draft.csv`

**4. Rapat adjudikasi (±1 jam).**

1. Buka `anotasi_final_draft.csv`.
2. Putuskan setiap baris bertanda `DISKUSI`. Kebijakannya: semua perbedaan didiskusikan, tidak ada
   yang diputuskan otomatis.
3. Hapus tanda `DISKUSI`.
4. Simpan hasilnya sebagai `data\annotation\anotasi_final.csv`.

**5. Tahap 2: skor dan tabel bab.**

```powershell
powershell -ExecutionPolicy Bypass -File scripts\minggu2.ps1 -Final
```

Keluarannya:

| Berkas | Isi |
|---|---|
| `reports\evaluation\scores.json` | Precision/recall/F1 per jenis entitas, micro-average, per korpus, bootstrap 95% |
| `reports\evaluation\errors.csv` | Daftar galat, untuk analisis galat |
| `reports\evaluation\tabel_bab.md` | Tabel siap tempel ke bab |

**Aturan.** Yang dilaporkan adalah skor split **test**. Kamus **tidak boleh** diubah setelah melihat
hasil split test. Kalau terpaksa diubah, tulis sebagai keterbatasan.

---

## 6. Analisis galat (Minggu malam – Senin 09.00)

Setiap anggota menganalisis galat **untuk entitas domain miliknya** dari `reports\evaluation\errors.csv`:

| Anggota | Domain milik |
|---|---|
| Agil | Data Analytics, Business Analysis, Project Management, Professional Skills, Office Tool |
| Andie | Backend, Frontend, UI/UX Design |
| Pradipta | Data Engineering, Machine Learning & AI, Database |
| Hisyam | DevOps, Cloud Computing, Networking & System Administration, Cybersecurity, IT Support |
| Maulana | Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development |

Untuk setiap galat, kelompokkan penyebabnya:

- alias kurang;
- alias terlalu umum (false positive);
- konteks negatif;
- peran salah;
- anotasi meragukan.

Lalu beri contoh 2–3 kalimat. Tulis hasilnya di bab irisan masing-masing
(`docs/laporan/bab-irisan-<nama>.md`).

---

## 7. Rekap kewajaran (setelah penilai mengembalikan lembar)

```powershell
.\.venv\Scripts\python.exe scripts\rekap_kewajaran.py data\annotation\kewajaran_penilai1.csv data\annotation\kewajaran_penilai2.csv
```

Tulis hasilnya di bagian **[ISI SETELAH PENILAIAN]** di `docs/laporan/bab-hasil-analisis-jaringan.md`.
Contoh kalimatnya: "8 dari 10 entitas teratas dan 3 dari 4 komunitas dinilai wajar oleh dua penilai,
dengan kesepakatan 12/14 butir".

---

## 8. Mengisi laporan (Senin 14 Des pagi)

| Bagian | Berkas | Sumber angka |
|---|---|---|
| Tabel skor (`[ISI SETELAH ANOTASI]`) | `docs/laporan/bab-praproses-evaluasi.md` | `reports/evaluation/tabel_bab.md` |
| Kesepakatan sebelum adjudikasi (`[ISI]`) | `docs/laporan/bab-praproses-evaluasi.md` | `reports/evaluation/agreement.json` |
| Telaah kewajaran | `docs/laporan/bab-hasil-analisis-jaringan.md` | keluaran `rekap_kewajaran.py` |
| Analisis galat | `docs/laporan/bab-irisan-*.md` | langkah 6 |
| Hasil inferensi dan penjelasan | `docs/laporan/irisan/*.md`, `docs/review/tinjauan-aturan-inferensi.md` | sudah terisi |

Yang perlu diputuskan di rapat sebelum laporan final:

- Sahkan keputusan domain Andie (Database, CMS, Office Tool).
- Setujui perubahan R4 ke NPMI lima pemicu terkuat (perlakuan 30).
- `Contoh-Hasil-Explain-FP-RSBP.docx` sudah usang di bagian R4. Putuskan apakah tetap dipakai;
  versi terbaru ada di [penjelasan-rsbp-explain.md](penjelasan-rsbp-explain.md).

---

## 9. Penutup

1. Catat perlakuan baru di `docs/perlakuan/` (nomor 32 dan seterusnya), lalu tambahkan barisnya di
   `docs/perlakuan/README.md`.
2. Jalankan tes sebelum commit:

   ```powershell
   .\.venv\Scripts\python.exe -m unittest discover -s tests
   ```

3. Commit per fitur, lalu push:

   ```powershell
   git push
   ```

---

## Kalau kamus atau data berubah (jarang; hindari setelah melihat split test)

Jalankan ulang seluruh pipeline secara berurutan. Neo4j harus menyala dan `NEO4J_PASSWORD` sudah dimuat.

```powershell
.\.venv\Scripts\python.exe -m rsbp preprocess
.\.venv\Scripts\python.exe -m rsbp check-taxonomy
.\.venv\Scripts\python.exe -m rsbp extract
.\.venv\Scripts\python.exe -m rsbp import --twice
.\.venv\Scripts\python.exe -m rsbp integrity
.\.venv\Scripts\python.exe -m rsbp infer
.\.venv\Scripts\python.exe -m rsbp network --write-neo4j
.\.venv\Scripts\python.exe scripts\visualisasi_neo4j.py
.\.venv\Scripts\python.exe scripts\cek_kueri_penjelasan.py
.\.venv\Scripts\python.exe scripts\kerja_irisan.py
.\.venv\Scripts\python.exe scripts\tulis_bab_irisan.py
```

Hasil yang harus dicek:

- `check-taxonomy` menunjukkan 0 siklus.
- `integrity` menunjukkan 0 anomali.
- `infer` menunjukkan 113/113 dan `mismatch_vs_offline` kosong.
- `cek_kueri_penjelasan` menunjukkan 0 ketidakcocokan.

Lembar kewajaran hanya dibangun ulang (`scripts\buat_lembar_kewajaran.py`) bila **belum** dikirim
ke penilai.

---

## Masalah umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| Neo4j Desktop: *port 7687 is already in use* | Container Docker proyek sedang menyala | Pakai container itu (lihat langkah 0), atau jalankan `docker compose stop` dulu bila memang butuh Desktop |
| `check-db` gagal / `connected: false` | Docker Desktop atau container mati, atau password belum dimuat | Jalankan `docker compose up -d`, tunggu ±20 detik, muat `$env:NEO4J_PASSWORD`, lalu coba lagi |
| Tidak menemukan `.env` | Mencari di folder `FP`, bukan `FP-RSBP` | Buka dengan `notepad C:\Users\agill\Documents\Sem_5\RSBP\FP-RSBP\.env` |
| Graf di Browser tidak muncul semua | Batas tampilan 300 simpul | Naikkan *Initial node display* di Settings, atau tampilkan per lapisan |
| `minggu2.ps1` berhenti di validasi | Ada nama tidak baku di lembar anotasi | Perbaiki sesuai saran bersama anotatornya, lalu jalankan ulang |
| `minggu2.ps1 -Final` menolak berjalan | Masih ada tanda `DISKUSI` | Selesaikan adjudikasi dan hapus tandanya |
| Karakter aneh atau error `charmap` di output | Encoding konsol Windows | Jalankan `$env:PYTHONIOENCODING = "utf-8"` |

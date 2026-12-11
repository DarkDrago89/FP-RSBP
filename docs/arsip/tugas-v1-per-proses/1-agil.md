# Tugas 1 — Agil: Pra-pemrosesan + Kamus Technology (+ Koordinator Evaluasi)

## ✅ Fokus MINGGU INI (Sen 7 – Min 13 Des 2026) — wajib selesai

Kode tahapmu sudah jalan. Minggu ini kamu memastikan isinya benar dan menggerakkan anotasi,
karena skor evaluasi di Minggu 2 bergantung padanya.

- [ ] Jalankan `rsbp preprocess` dan `rsbp audit`; cocokkan angka dengan tabel "Hasil saat ini".
- [ ] Periksa 494 lowongan yang dikeluarkan (`data/processed/postings.csv`, kolom `in_scope=0`):
      setuju/tidak dengan aturan judul non-IT? Catat keputusan di sini.
- [ ] Tinjau `technology.csv`: alias yang salah/kurang (lihat `rsbp unmapped`, **jangan** melihat
      entri split test). Kirim perubahan ke Pradipta paling lambat **Kamis 10 Des** (pembekuan kamus).
- [ ] Bagikan `anotasi_template.csv` ke dua anotator — usulan: **Andie (A)** dan **Maulana (B)**,
      yang tidak menulis aturan ekstraksi. Target anotasi 100 entri selesai **Min 13 Des**.

## 📅 Minggu 2 (14 – 20 Des)

- [ ] `rsbp eval-agreement` → adjudikasi perbedaan → `anotasi_final.csv`.
- [ ] `rsbp eval-score` setelah kamus beku; laporkan skor split **test**.
- [ ] Tulis bab pra-pemrosesan + evaluasi (draf di bawah).

## Tanggung jawab

| Bagian | Keluaran |
| --- | --- |
| Pra-pemrosesan | Script cleaning: case folding khusus pencocokan, hapus spasi ganda/entitas HTML/zero-width, deduplikasi, filter cakupan IT |
| Kamus Technology | `resource/dictionaries/technology.csv`: nama baku, alias, kategori induk (`ISA`), alias pendek ambigu |
| Koordinator evaluasi | Split 100 entri `seed=42` (60 dev / 40 test), template anotasi, skor precision/recall/F1, kesepakatan anotator |

## Berkas milik

- `src/rsbp/text.py` — `match_view` (casefold dengan panjang tetap agar span evidence valid), `clean_display`, `split_sentences`
- `src/rsbp/preprocess.py` — gabung 7 sumber → `data/processed/entries.csv` & `postings.csv`
- `src/rsbp/data.py` — audit CSV Mendeley (dari setup awal)
- `src/rsbp/evaluate.py` — split, skor, kesepakatan
- `resource/dictionaries/technology.csv` — 235 teknologi
- `data/annotation/split.csv`, `anotasi_template.csv`, `kasus_sulit_template.csv`
- `docs/evaluasi/pedoman-anotasi.md`
- `tests/test_text_preprocess.py`, `tests/test_evaluate.py`, `tests/test_data.py`

## Menjalankan

```powershell
.\.venv\Scripts\python.exe -m rsbp audit
.\.venv\Scripts\python.exe -m rsbp preprocess
.\.venv\Scripts\python.exe -m rsbp eval-split          # menolak menimpa split yang sudah ada
.\.venv\Scripts\python.exe -m unittest tests.test_text_preprocess tests.test_evaluate -v
```

## Hasil saat ini (terukur)

| Sumber | Baris dibaca | Duplikat dibuang | Lowongan unik | Entri dalam cakupan |
| --- | ---: | ---: | ---: | ---: |
| Mendeley v3 (primer) | 776 | 0 | 776 kalimat | 776 |
| Glints 1–3 | 419 | 104 (URL) | 315 | 267 |
| Jobstreet 1–2 | 433 | 69 (URL) + 35 (deskripsi identik) | 329 | 4.672 |
| Workbook Web Developer | 2.649 | 321 baris identik + 21 deskripsi identik | 2.307 | 4.025 |
| **Total** | | | | **9.740 entri** (8.366 kalimat, 1.374 daftar tag) |

- 494 lowongan portal dikeluarkan karena judul non-IT (graphic/fashion/interior designer,
  digital marketing, data entry, admin). Judul yang memuat kata kunci IT (mis. "Sales Data
  Analyst", "Salesforce Developer") tetap dipertahankan.
- Kamus Technology: 235 entri, 61 di antaranya berkategori ganda/tiga tingkat; alias artefak
  scraping workbook (`PH P`, `CS S`, `SAS S`, `React J S`, `Node J S`, `GC P`) dipetakan eksplisit.
- Split evaluasi: 100 entri dari 100 kelompok lowongan berbeda → tidak ada kebocoran
  kelompok antar-split; dev 30 primer + 30 tambahan, test 20 + 20. Dibuat **sebelum** kamus dituning.

## Draf bab laporan: Pra-pemrosesan dan Rancangan Evaluasi

Data primer Mendeley v3 (776 kalimat) digabung dengan enam berkas portal (Glints, Jobstreet,
workbook Web Developer). Unit analisis adalah *entri*: satu kalimat, atau satu daftar tag skill
untuk sumber yang tidak menyediakan deskripsi (Glints, LinkedIn, Techinasia). Teks mentah tidak
diubah; setiap entri menyimpan `raw_start`/`raw_end` sehingga setiap evidence dapat ditelusuri ke
posisi aslinya. Case folding hanya dipakai untuk pencocokan dan dibuat dengan panjang karakter yang
sama dengan teks asli. Tanda baca teknologi (Node.js, .NET, C++, C#) tidak dipotong; pemecah
kalimat tidak memisah pada "e.g.", "dll.", atau titik di dalam nama teknologi.

Deduplikasi dilakukan bertingkat: URL ternormalisasi, baris identik (workbook tanpa URL), lalu
deskripsi identik ≥ 200 karakter. Kalimat identik dalam lowongan yang sama disimpan sekali.

Evaluasi ekstraksi memakai 100 entri (`seed=42`), satu entri per kelompok lowongan, 60 untuk
pengembangan aturan dan 40 sebagai evaluasi tertahan. Ukuran: precision, recall, F1 per jenis
entitas (Technology, Skill) dan micro-average, dengan pencocokan himpunan nama baku per entri.
Kasus sulit (40 entri: alias pendek, tanda baca, flag) dilaporkan terpisah.

## Catatan penting

- Label emas **harus diisi manusia** (dua anotator) — skor P/R/F1 belum ada dan tidak boleh
  dikarang. Salin template menjadi `anotasi_A.csv` dan `anotasi_B.csv`, ikuti
  `docs/evaluasi/pedoman-anotasi.md`.
- Skor split **test** adalah hasil yang dilaporkan; split dev hanya untuk memperbaiki aturan.
- Batasan proposal 1.5.1 (hanya Mendeley) berubah karena dataset portal ditambahkan —
  konsultasikan ke dosen dan sebutkan di laporan; hasil "primer saja" tetap tersedia.

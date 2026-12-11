---
name: rsbp-data
description: Audit dan siapkan korpus Mendeley FP-RSBP dengan provenance kalimat, flag kualitas, serta batasan dataset proposal. Gunakan saat membaca atau mengubah tahap data proyek ini.
---

# Data FP-RSBP

Gunakan root repo sebagai direktori kerja. Baca `docs/analysis/dataset-review.md`
dan snapshot profil `docs/analysis/resource-profile.json` untuk konteks sumber.

- Jalankan `.venv\Scripts\python.exe -m rsbp audit` sebelum transformasi baru.
- Sumber utama adalah `resource/mendeley/zzy8v7ggkz-v3/job_sentences.csv`.
  `metadata.json` dan `references/download-manifest.json` menyimpan versi, lisensi, serta checksum.
  Angka baseline 776 kalimat adalah hasil audit versi ini; periksa ulang jika sumber berubah.
- Pertahankan raw; tulis turunan ke `data/processed/`. Gunakan `sent_id` sebagai provenance.
  `posting_id_inferred` bukan ID asli terverifikasi. Unit utama co-occurrence adalah kalimat.
- Flag kosong adalah nilai sah. Flag gabungan dipisah `;`, satu kalimat dihitung satu kali.
  Jangan membuang flag `short`, kalimat pendek, atau near duplicate tanpa aturan eksperimen yang dicatat.
- CSV lama `CSVFINAL2JobDataOneRow.csv` mengandung koma tidak di-quote.
  Untuk audit baca satu teks per baris fisik; jangan gunakan parser koma dengan skip bad lines.
  File tersebut tumpang tindih dengan CSV utama dan tidak boleh ditambahkan sebagai sampel baru.
- Pertahankan code-mixing dan tanda baca teknologi. Casefold/HTML cleanup dibuat sebagai
  representasi turunan dengan pemetaan ke teks asli agar span evidence tetap benar.
- Sejak 7 Des 2026 Glints 1–3, Jobstreet 1–2 dan workbook Web Developer masuk sebagai korpus
  tambahan (`corpus=tambahan`) melalui `rsbp preprocess`; Mendeley tetap `corpus=primer`.
  Unit: kalimat (deskripsi) atau daftar tag (Glints/LinkedIn/Techinasia). Deduplikasi: URL
  ternormalisasi, baris identik, deskripsi identik >= 200 karakter. Judul non-IT dikeluarkan
  dengan aturan yang tercatat di `postings.csv`. Lisensi data portal belum terverifikasi.
- Perubahan parser/normalisasi harus punya tes contoh rusak dan contoh teknologi bertanda baca.

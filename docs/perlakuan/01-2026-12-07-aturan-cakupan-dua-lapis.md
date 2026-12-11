# 01 — Aturan cakupan dua lapis (7 Des 2026)

**Tujuan.** Lowongan non-IT yang lolos filter judul dikeluarkan, tanpa membuang lowongan IT
yang judulnya memuat kata seperti "finance" atau "warehouse".

**Yang dilakukan.**
- Meninjau 494 lowongan yang dikeluarkan (semua setuju non-IT) dan 278 lowongan yang lolos tanpa
  peran terdeteksi dari judul. Dari situ ditemukan 26 lowongan non-IT yang bocor.
- `OUT_OF_SCOPE_TITLE` ditambah (masih bisa dikalahkan kata kunci IT): entry data, staff warehouse,
  staff finance, finance strategic, surveyor, data collect, promo specialist, politik, judul generik
  Designer/Digital Designer.
- Lapis baru `HARD_OUT_OF_SCOPE_TITLE` (berlaku walau ada kata IT): footwear, kurir/courier,
  drafter, HSE/health safety, electrical technician.

**Berkas berubah.** `src/rsbp/preprocess.py`, `tests/test_text_preprocess.py`
(`test_scope_review_rules`), `data/processed/postings.csv`, `entries.csv`,
`reports/preprocess/summary.json`.

**Hasil.** Lowongan dikeluarkan 494 → 520; entri dalam cakupan 9.740 → 9.710. Split evaluasi
tetap 100/100 (tidak ada entri split yang terdampak). Yang sengaja tetap masuk: Data Warehouse
Engineer, Data Analyst (Finance), IT Solution Engineer – Finance Systems.

**Mengembalikan.** Pakai `preprocess.py` dari zip 1 awal, lalu jalankan `rsbp preprocess`.

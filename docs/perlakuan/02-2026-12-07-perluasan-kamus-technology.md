# 02 — Perluasan kamus Technology (7 Des 2026)

**Tujuan.** Menutup celah kamus yang terlihat di tag tak terpetakan, tanpa melihat split test.

**Yang dilakukan.**
- `scripts/review_kamus.py` membuat daftar kandidat dari entri di luar split test:
  `reports/review/kandidat_tag_tak_terpetakan.csv` dan `konteks_alias_ambigu.csv`.
- `scripts/perubahan_kamus_technology.py` (idempoten) menerapkan perubahan:
  52 teknologi baru, alias tambahan untuk 24 entri lama (artefak scraping seperti `soa p` atau `jav a`,
  typo seperti `hibernete`, nama turunan seperti `jsp` atau `linq`), serta menghapus alias generik
  `spreadsheet`/`spreadsheets` dari Google Sheets.

**Berkas berubah.** `resource/dictionaries/technology.csv` (235 → 287 teknologi),
`data/processed/entry_predictions.csv`, `nodes.csv`, `edges.csv`, `evidence.csv`,
`reports/review/ekstraksi_sebelum.json`, `ekstraksi_sesudah.json`.

**Hasil (9.710 entri yang sama).** Penyebutan Technology 9.148 → 9.511; teknologi yang muncul
205 → 257; entri tanpa entitas 32,72% → 32,43%; `USES_TECH` 1.274 → 1.371; `CO_OCCURS_WITH`
8.475 → 9.228. Validasi taksonomi: 0 siklus, 0 alias bentrok.

**Mengembalikan.** Pakai `technology.csv` dari zip 1 awal. Diff lengkap ada di
`serah-terima/technology.csv.diff`.

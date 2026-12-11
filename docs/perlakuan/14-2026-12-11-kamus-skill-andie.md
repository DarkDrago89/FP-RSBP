# 14 — Kamus Skill dan keputusan domain, bagian Andie (11 Des 2026)

Rincian lengkap ada di `..\FP-Andie\docs\review\tinjauan-andie.md`.

**Yang dilakukan.**
- `rsbp check-taxonomy`: 0 siklus, 0 alias bentrok.
- Penempatan domain yang diperdebatkan (Database, CMS, Office Tool) **dipertahankan**, dengan
  alasan yang dicatat. Keputusan ini perlu disahkan tim.
- `FP-Andie\scripts\perubahan_kamus_skill.py` (idempoten): **9 skill baru** (80 → 89) dan alias
  tambahan untuk 13 skill lama. Kandidat diambil dari tag yang masih tak terpetakan sesudah kamus
  Technology Agil, di luar split test.
- Setiap alias baru dicek dengan contoh konteks (di luar split test). `algorithms`/`algoritma`
  (85 penyebutan) **dibuang** karena di konteks ML berarti algoritma model. `data structure` dan
  `struktur data` tunggal juga dibuang.

**Temuan ketergantungan.** Skill Pengolahan Spreadsheet memakai alias `spreadsheet`, yang sudah
dihapus Agil dari Google Sheets. Dengan `technology.csv` versi zip, validator gagal (2 alias
bentrok). Karena itu `FP-Andie\resource\dictionaries\technology.csv` disamakan dengan versi Agil,
dan kedua kamus harus dibekukan bersama.

**Berkas berubah (FP-Andie).** `resource/dictionaries/skill.csv`, `technology.csv` (pendukung),
`scripts/perubahan_kamus_skill.py`, `serah-terima/skill.csv.diff`, `docs/review/tinjauan-andie.md`,
`reports/check_taxonomy.json`.

**Mengembalikan.** Pakai `skill.csv` dari zip 2. Diff ada di `serah-terima/skill.csv.diff`.

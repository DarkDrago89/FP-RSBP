# 09 — Skor per korpus, interval bootstrap, laporan kesepakatan, tabel bab (11 Des 2026)

**Tujuan.**
- AGENTS.md mewajibkan hasil **korpus primer saja** ikut dilaporkan, tetapi `eval-score` belum
  memecahnya.
- Sampel uji hanya 40 entri, jadi F1 perlu ukuran ketidakpastian.
- Angka untuk laporan tidak boleh disalin manual dari layar.

**Yang dilakukan (TDD: 4 tes ditulis dulu, gagal, lalu kode dibuat).**
- `run_scoring` sekarang menambah `by_corpus` per split, dengan korpus dibaca dari `split.csv`.
  Entri di luar split diberi korpus `di_luar_split`.
- `bootstrap_f1`: interval persentil 95% micro-F1, 1.000 ulangan, `seed=42`, resampling per
  **entri** (sesuai unit sampling split). Bila tidak ada positif sama sekali, hasilnya `None`.
- `errors.csv` mendapat kolom `corpus`.
- `agreement(..., out_dir)`: perintah `eval-agreement` menyimpan `reports/evaluation/agreement.json`
  dan `disagreements.csv`.
- `bab_tables` dan perintah baru `rsbp eval-tables`: menghasilkan
  `reports/evaluation/tabel_bab.md` dengan desimal koma dan "–" untuk nilai tak terdefinisi.

**Berkas berubah.** `src/rsbp/evaluate.py`, `src/rsbp/__main__.py`, `tests/test_evaluate.py`
(kelas `ReportingTests`).

**Hasil.** `tests.test_evaluate`: 9 tes lulus.

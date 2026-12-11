# 03 — Alat validasi dan adjudikasi anotasi (7 Des 2026)

**Tujuan.** Typo nama di label emas tidak boleh terhitung sebagai galat sistem, dan
penggabungan dua anotator harus bisa diulang.

**Yang dilakukan.**
- `validate_annotation` dan perintah `rsbp eval-validate --file`: memeriksa nama baku, baris
  hilang, berlebih, atau ganda, memberi saran nama terdekat (difflib, cutoff 0,6), dan membaca
  entitas baru dari catatan `BARU: nama`.
- `prepare_adjudication` dan perintah `rsbp eval-adjudicate`: label yang sama diisi otomatis,
  label yang berbeda ditandai `DISKUSI`.
- `resolve_conflict` sengaja dibiarkan `TODO(human)`. Default-nya `None`, artinya semua perbedaan
  dibawa ke diskusi.

**Berkas berubah.** `src/rsbp/evaluate.py`, `src/rsbp/__main__.py`, `tests/test_evaluate.py`
(`AnnotationToolTests`).

**Hasil.** Tes lulus. Alat ini dipakai oleh `scripts/minggu2.ps1` (perlakuan 10).

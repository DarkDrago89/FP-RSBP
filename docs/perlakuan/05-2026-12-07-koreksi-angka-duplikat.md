# 05 — Koreksi angka duplikat 573 → 550 (7 Des 2026)

**Temuan.** `docs/review/tinjauan-minggu-1.md` menulis 573 duplikat. Data menunjukkan 550:
4.277 baris dibaca − 3.727 lowongan unik. Angka ini sama di `reports/preprocess/summary.json`
(jumlah `duplicates_dropped`) dan di `postings.csv` (baris dengan `duplicate_of` terisi).

**Yang dilakukan.**
- Baris tinjauan dikoreksi menjadi 550, dengan rumusnya ditulis supaya bisa dicek ulang.
- Di `serah-terima-Pradipta.zip` dan `paket-Andie-…zip` **hanya berkas tinjauan yang diganti**.
  Entri lain disalin byte demi byte, sehingga dua CSV bukti versi sebelum perubahan kamus di
  paket Pradipta tidak tertimpa.
- Zip gabungan `FP-RSBP-semua-paket.zip` dibuat ulang. Zip 1 awal tetap identik
  (sha256 `ec063426ee48`), dan `TUGAS-Agil.md` dipertahankan di zip HASIL.

**Mengembalikan.** Paket versi lama disimpan sementara di folder scratchpad sesi (bisa hilang
saat pembersihan sistem).

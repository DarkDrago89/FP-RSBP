# 28 — Panduan explain diisi untuk semua peran (12 Des 2026)

**Permintaan.** "isi semua aja, ga perlu dibagi-bagi, pembagiannya nanti aja" dan "pembagiannya hanya
formalitas saja". Panduan `docs/panduan/penjelasan-rsbp-explain.md` sebelumnya hanya berisi enam contoh,
satu per irisan anggota.

**Perubahan.**
- Pembagian per anggota dihapus dari panduan: kolom pemilik irisan di tabel aturan, label anggota di
  contoh, dan daftar contoh per anggota.
- Bagian 5 baru, **Ringkasan semua peran**:
  - tabel ikhtisar ke-23 peran (entri, domain, teknologi eksplisit/kandidat, ambang R3, jumlah skill
    inti, pelengkap teratas);
  - penjelasan lengkap R5/R1/R2/R3/R4 untuk setiap peran, masing-masing dengan perintahnya.
- Bagian 6, **Contoh penjelasan satu entitas**: lima contoh dikelompokkan menurut jenis kesimpulan
  (negatif, eksplisit dengan rantai ISA, eksplisit, kandidat, skill inti terhadap ambang).
- Daftar nama peran yang terpisah dihapus, karena tabel ikhtisar sudah memuat ke-23 peran dan tautannya.
- Tautan README disesuaikan.
- Dokumen Word `Contoh-Hasil-Explain-FP-RSBP.docx` tidak diubah.

**Verifikasi.**
- Keluaran yang dijalankan saat ini masih identik dengan enam contoh di dokumen Word.
- Ambang R3 ke-23 peran sama dengan tabel ambang di `kueri-penjelasan-neo4j.md` (0 beda).
- 36 tautan dalam panduan tidak ada yang rusak.
- 35 perintah `rsbp` di panduan dijalankan dan semuanya berhasil. `preprocess` dan `extract` sudah diuji
  di perlakuan 27 dan menghasilkan data yang identik.
- Tidak ada lagi nama anggota di panduan. "Agil" hanya muncul sebagai bagian dari kata "Agile".

**Catatan untuk tim.** Kolom *pelengkap teratas* memperlihatkan masalah R4 yang sudah diketahui: skill
umum seperti Pengembangan Perangkat Lunak dan Analisis Data menjadi pelengkap teratas di banyak peran.
Kolom ini sengaja tidak diubah di panduan, karena perbaikannya ada di aturan R4.

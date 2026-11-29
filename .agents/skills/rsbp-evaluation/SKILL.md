---
name: rsbp-evaluation
description: Evaluasi ekstraksi entitas, keutuhan graf, aturan inferensi dan analisis jaringan FP-RSBP dengan label manual dan pelaporan batas bukti.
---

# Evaluasi FP-RSBP

Baca bagian evaluasi `docs/analysis/dataset-review.md` dan bagian 3.8 proposal.
Rencana sampel awal belum merupakan dataset berlabel.

- Simpan split pengembangan dan evaluasi tertahan sebelum tuning kamus atau ambang.
  Jika memakai kelompok posting hasil inferensi, jangan membaginya ke split berbeda.
- Role yang diturunkan dari skill tidak boleh menjadi ground truth untuk mengevaluasi
  skill yang sama. Label manual perlu dibuat, diperiksa dan disagreement diselesaikan.
- Ukur precision, recall, F1 per jenis entitas dan micro-average; jelaskan unit serta
  pencocokan span/canonical ID. Kasus tanpa positif harus memiliki definisi denominator jelas.
- Laporkan coverage, baris berflag, kalimat tanpa entitas dan kesalahan aturan.
  Kasus sulit yang dipilih sengaja dilaporkan terpisah dari estimasi sampel acak.
- Periksa node ganda, edge di luar skema, siklus taksonomi, isolates dan idempotensi import.
  Uji inferensi dengan jawaban manual, termasuk contoh yang seharusnya tidak menghasilkan kesimpulan.
- Bedakan frekuensi kalimat, banyak tetangga dan jumlah posting hasil inferensi.
  Evaluasi perubahan centrality/komunitas saat flag atau ambang berubah.
- Jangan menyebut kandidat hasil domain inheritance sebagai skill yang pasti diminta iklan.
  Jangan mengklaim tren waktu, representasi nasional, atau skor performa tanpa data pendukung.
- Catat versi data/dependency, seed, parameter dan aturan. Bedakan tes unit lulus,
  database berhasil diakses, dan hasil penelitian yang sudah dievaluasi.

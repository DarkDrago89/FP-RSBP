# 31 — Lembar kewajaran dibangun ulang dari graf beku v2 (12 Des 2026)

**Permintaan.** "langsung lanjutkan setelah itu", yaitu lanjut setelah commit perbaikan R4. Semua
butir ☐ di `docs/tugas/` butuh manusia (anotasi silang, lalu analisis galat), jadi yang dikerjakan
adalah persiapan yang menghalangi langkah manusia berikutnya.

**Masalah.** `data/annotation/kewajaran_isian.csv` masih berisi butir dari graf integrasi pra-beku
(11 Des): 4 komunitas berukuran 106/92/88/58 simpul. Graf beku v2 punya 6 komunitas (118/115/89/30
simpul, ditambah dua simpul terpencil). Komunitas kompetensi umum kini terpisah. Urutan PageRank juga
bergeser: JavaScript #1, dan Analisis Data kini 786 entri, bukan 844. Kuesioner sendiri mewajibkan lembar
dibangun ulang setelah kamus beku dan sebelum dikirim ke penilai.

## Yang dikerjakan

| Langkah | Hasil |
| --- | --- |
| Cek sumber | `reports/network/` lebih baru dari `data/processed/nodes.csv` dan cocok dengan graf beku (354 simpul, 10.087 relasi, 6 komunitas) |
| Skrip baru | `scripts/buat_lembar_kewajaran.py`: 10 entitas PageRank teratas graf gabungan dan komunitas ≥ 3 simpul. Keterangan hanya berisi fakta, dan kolom penilaian selalu kosong |
| Lembar | `data/annotation/kewajaran_isian.csv`: 14 butir (10 entitas, 4 komunitas). Komunitas 4 (ArcGIS) dan 5 (JWT) adalah simpul terpencil dan tidak dinilai |
| Tes | `tests/test_lembar_kewajaran.py`: memastikan butir PageRank terurut, komunitas kecil dilewati, anggota dipotong ke 12, dan kolom penilaian kosong. Total 75 tes lolos |
| Kuesioner | `docs/evaluasi/kuesioner-kewajaran.md`: tanggal bangun ulang, catatan dua simpul terpencil, dan cara membangun ulang |
| Daftar tersisa | `docs/perlakuan/README.md`: butir 3 (pembekuan kamus) dan 6 (kebijakan adjudikasi) ditandai sudah ditetapkan; butir 5 tinggal dikirim |

## Tidak dikerjakan

- **Penilaian kewajaran tidak diisi.** Penilaian harus dari pihak berlatar TI di luar tim.
- **Gambar untuk penilai tidak dibuat ulang.** `reports/figures/jaringan_gabungan.png` dan
  `neo4j_S5.png` sudah dari graf beku (12 Des 08.03 dan 08.16).

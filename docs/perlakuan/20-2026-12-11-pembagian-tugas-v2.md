# 20 — Pembagian tugas v2: per irisan pengetahuan (11 Des 2026)

**Pemicu.** Masukan dosen (8 Des 2026): pekan ini tim seharusnya sudah masuk ke representasi dan
pembentukan rule. Pembagian juga perlu diubah supaya setiap anggota punya andil di setiap tahap,
dari knowledge acquisition sampai visualization, bukan satu orang satu proses.

**Yang diubah.**
- Ke-23 JobRole dibagi ke 5 irisan (Data & Bisnis; Web & Desain; Data Engineering & AI;
  Infrastruktur & Keamanan; Rekayasa PL & Enterprise). Setiap anggota mengerjakan irisannya di
  tujuh tahap: akuisisi, representasi, pembentukan rule, inferensi, visualisasi, evaluasi, laporan.
- Setiap domain level 2 punya satu pemilik kamus. Bebannya 58–83 entri kamus per orang.
- Lima aturan, satu per orang: R1 Pewarisan domain (Andie), R2 Teknologi implisit (Hisyam),
  R3 Skill inti (Agil), R4 Skill pelengkap (Maulana), R5 Penetapan JobRole (Pradipta).
- Anotasi silang menggantikan skema A = Andie, B = Maulana: setiap anggota melabeli 40 entri, dan
  setiap entri punya dua anotator berbeda.
- Tanggung jawab lintas (integrator) dipertahankan, tetapi bukan satu-satunya tugas siapa pun.

**Berkas (repo `..\FP-RSBP`).**

| Berkas | Isi |
| --- | --- |
| `docs/pembagian-tugas.md` | Pembagian v2: irisan, matriks andil per tahap, jadwal, anotasi silang. Salinannya juga di `FP/docs/` |
| `docs/tugas/1-agil.md` … `5-maulana.md` | Checklist per anggota per tahap |
| `docs/arsip/pembagian-tugas-v1-per-proses.md`, `docs/arsip/tugas-v1-per-proses/` | Versi lama, disimpan sebagai rujukan teknis |
| `scripts/anotasi_silang.py` | `bagi` (5 lembar @40 entri, stratifikasi split × korpus, seed 42) dan `gabung` (membentuk ulang anotasi_A/B, menolak entri hilang atau anotator salah) |
| `tests/test_anotasi_silang.py` | 2 tes (ditulis sebelum kode), lulus |
| `data/annotation/anotasi_silang/` | `anotasi_<Nama>.csv` × 5 dan `pembagian_anotasi.csv` |

Dokumen Word: `RSBP\Pembagian-Tugas-FP-RSBP-v2.docx` (8 halaman landscape; halaman 4–8 satu
halaman per anggota). Versi v1 (`Pembagian-Tugas-FP-RSBP.docx`) tidak ditimpa.

**Verifikasi.** 51 tes repo utama lulus. Lembar: 5 × 40 entri, setiap blok 12 dev + 8 test, dan
setiap entri punya anotator A ≠ B. Perintah `bagi` menolak menimpa lembar yang sudah ada.

**Keterbatasan baru (wajib dilaporkan).** Semua anotator juga ikut menyusun aturan. Mitigasinya:
anotasi tanpa melihat prediksi, dua anotator per entri, adjudikasi, dan split test tidak dipakai
untuk penyetelan.

**Belum dikerjakan.** Langkah persiapan di jadwal (Jum 11 Des): menggabungkan hasil folder `FP`,
`FP-Andie`, dan `FP-Maulana` ke repo `FP-RSBP`, supaya semua anggota bekerja di satu repo. Sampai
itu dilakukan, kode `evaluate.py` versi baru, kamus versi baru, dan `minggu2.ps1` masih hanya ada
di folder masing-masing.

## Revisi jadwal (11 Des 2026): tenggat akhir Senin 14 Desember

Tenggat akhir proyek adalah **Senin 14 Des**, jadi jadwal 11–20 Des dipadatkan ke 11–14 Des:

| Waktu | Tahap |
| --- | --- |
| Jum 11 Des malam | Integrasi ke satu repo, bagikan dokumen, mulai akuisisi |
| Sab 12 Des s.d. 12.00 | Akuisisi + representasi selesai, usulan kamus ke Pradipta |
| Sab 12 Des siang–malam | Draf aturan, mulai anotasi silang, lembar kewajaran dikirim |
| Sab 12 Des 20.00 | Kamus beku, ekstraksi, impor Neo4j final |
| Min 13 Des s.d. 12.00 | Aturan final + kueri uji, anotasi silang selesai |
| Min 13 Des 13.00–21.00 | Inferensi, visualisasi, kesepakatan + adjudikasi daring + skor |
| Min 13 Des 23.00 | Draf laporan masuk |
| Sen 14 Des pagi | Analisis galat, kewajaran (bila ada jawaban), penyuntingan, pengumpulan |

Aturan baru: bila penilai kewajaran belum menjawab sampai Senin pagi, hal itu ditulis sebagai
keterbatasan dan tidak diisi sendiri. Dokumen yang diperbarui: `pembagian-tugas.md` (repo, FP,
FP-Andie, FP-Maulana, keempatnya identik), `docs/tugas/1–5`, Word v2, judul dan pengantar
`runbook-minggu-2.md`, serta indeks perlakuan.

**Pembaruan:** langkah persiapan (penggabungan ke satu repo) sudah diselesaikan di perlakuan 21.

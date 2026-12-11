# Kuesioner Kewajaran Hasil Analisis Jaringan (proposal 3.8)

Disiapkan 11 Desember 2026. **Penilaian harus diisi oleh pihak berlatar belakang TI** (dosen,
asisten, atau praktisi) yang tidak ikut menyusun pipeline. Tim tidak boleh mengisi atau mengubah
penilaian mereka.

## Cara pakai

1. Salin `data/annotation/kewajaran_isian.csv` menjadi `kewajaran_penilai1.csv` (dan
   `kewajaran_penilai2.csv` bila ada penilai kedua). Kirim satu salinan ke setiap penilai bersama
   dokumen ini dan gambar `reports/figures/jaringan_gabungan.png` serta `neo4j_S5.png`.
2. Penilai mengisi tiga kolom untuk setiap butir: `wajar (y/t/ragu)`, `skor 1-5`, dan `komentar`.
3. Rekap dengan perintah:
   ```powershell
   python scripts\rekap_kewajaran.py data\annotation\kewajaran_penilai1.csv data\annotation\kewajaran_penilai2.csv
   ```
4. Tulis hasilnya ke bab hasil, misalnya "8 dari 10 entitas teratas dan 3 dari 4 komunitas dinilai
   wajar oleh dua penilai, dengan kesepakatan 12/14 butir".

## Pesan pembuka untuk penilai (siap kirim)

> Kami memetakan kebutuhan skill dan teknologi IT dari iklan lowongan berbahasa Indonesia menjadi
> sebuah semantic network. Mohon bantuan Bapak/Ibu/Saudara menilai apakah hasil di lembar
> terlampir masuk akal menurut pengalaman di industri TI. Tidak ada jawaban benar atau salah.
> Pengisian kurang lebih 15 menit.

## Pertanyaan

**Bagian A — 10 entitas paling sentral (PageRank).** Untuk setiap entitas:
1. Apakah wajar entitas ini termasuk 10 kebutuhan paling sentral di lowongan IT Indonesia? (y/t/ragu)
2. Seberapa wajar? (1 = sangat tidak wajar, 5 = sangat wajar)
3. Komentar: entitas apa yang menurut Anda seharusnya ada di daftar ini?

**Bagian B — 4 komunitas (kelompok skill/teknologi yang sering muncul bersama).** Untuk setiap komunitas:
1. Apakah anggota-anggota teratasnya memang sering dibutuhkan bersama dalam satu jenis pekerjaan? (y/t/ragu)
2. Seberapa wajar pengelompokannya? (1–5)
3. Komentar: nama yang cocok untuk kelompok ini, dan anggota yang menurut Anda salah tempat.

**Pertanyaan penutup (tulis di kolom komentar butir terakhir):**
- Apakah ada kelompok pekerjaan IT penting yang tidak terwakili?
- Apakah dominasi skill umum (Komunikasi, Kerja Sama Tim) di posisi sentral sesuai pengalaman Anda?

## Catatan untuk tim

- Butir disusun dari graf integrasi pra-beku (kamus Agil + Andie, 11 Des). Setelah kamus beku,
  jalankan ulang `rsbp network`, lalu buat ulang lembar isian **sebelum** dikirim ke penilai.
- Jangan menambah penjelasan yang mengarahkan jawaban. Keterangan di lembar hanya berisi fakta
  (label, jumlah entri, domain dominan).

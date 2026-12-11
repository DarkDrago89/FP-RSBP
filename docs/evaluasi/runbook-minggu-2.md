# Runbook evaluasi akhir (Min 13 – Sen 14 Des, tenggat akhir Senin 14 Des) — Agil

Diperbarui 11 Des 2026. Urutan kerja setelah kelima lembar anotasi silang kembali (Min 13 Des 12.00)
dan kamus sudah dibekukan Pradipta (Sab 12 Des 20.00). Lembar digabung dulu menjadi
`anotasi_A.csv`/`anotasi_B.csv` dengan `python scripts\anotasi_silang.py gabung`. Target: skor
keluar Min 13 Des malam, supaya Senin pagi tinggal finalisasi laporan.

## 0. Persiapan

```powershell
# Pakai kamus final dari Pradipta, lalu ekstraksi ulang supaya prediksi memakai versi beku
.\.venv\Scripts\python.exe -m rsbp preprocess
.\.venv\Scripts\python.exe -m rsbp extract
```

Taruh berkas kiriman anotator di `data\annotation\anotasi_A.csv` dan `anotasi_B.csv`.

## 1. Tahap 1: validasi, kesepakatan, draf final (satu perintah)

```powershell
powershell -ExecutionPolicy Bypass -File scripts\minggu2.ps1
```

Skrip ini menjalankan `eval-validate` untuk A dan B. Kalau ada nama yang tidak baku, skrip
**berhenti** dan menampilkan saran nama terdekat. Perbaiki dulu bersama anotatornya, jangan
ditebak sendiri. Bila lolos, skrip lanjut ke `eval-agreement` (hasil disimpan di
`reports\evaluation\agreement.json` dan `disagreements.csv`), lalu `eval-adjudicate`
(menghasilkan `data\annotation\anotasi_final_draft.csv`).

## 2. Rapat adjudikasi (Agil + Andie + Maulana, ±1 jam)

Buka `anotasi_final_draft.csv`, putuskan setiap baris bertanda `DISKUSI`, hapus catatan
DISKUSI, lalu simpan sebagai `data\annotation\anotasi_final.csv`.

## 3. Tahap 2: skor dan tabel bab (satu perintah)

```powershell
powershell -ExecutionPolicy Bypass -File scripts\minggu2.ps1 -Final
```

Skrip menolak berjalan bila masih ada tanda `DISKUSI`. Ia memvalidasi berkas final, lalu
menjalankan `eval-score`. Hasilnya `reports\evaluation\scores.json` berisi skor per split,
pecahan per korpus (primer/tambahan), dan interval bootstrap 95%, serta `errors.csv` yang
memuat kolom korpus. Terakhir dijalankan `eval-tables`, yang menghasilkan
`reports\evaluation\tabel_bab.md`.

## 4. Penyelesaian

1. Tempel isi `tabel_bab.md` ke bagian `[ISI SETELAH ANOTASI]` di
   `docs/laporan/bab-praproses-evaluasi.md`.
2. Serahkan `reports/evaluation/errors.csv` ke Pradipta untuk analisis galat.
3. Catat perlakuannya di `docs/perlakuan/` (lihat README di sana).

## Aturan penting

- Laporkan skor split **test**. Split dev hanya untuk perbaikan aturan.
- Jangan mengubah kamus setelah melihat hasil split test. Jika kamus terpaksa diubah setelah
  itu, skor test tidak lagi tertahan dan harus disebut sebagai keterbatasan.
- Label emas hanya dari dua anotator manusia. Uji coba skrip memakai label sintetis hanya
  dilakukan di salinan sementara, tidak pernah di folder ini.

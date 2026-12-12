# Pemetaan label anotasi ke nama baku

Tim mengisi 100 entri split dengan label berbahasa natural
(`data/annotation/anotasi_bahasa_natural.csv`, salinan utuh dari berkas tim, tidak diubah).
Skor P/R/F1 hanya menghitung nama baku yang **persis sama** dengan kamus, jadi setiap label unik
harus diputuskan dulu. Usulan di lembar dibuat skrip dari string label kalian (bukan dari teks
lowongan dan bukan dari prediksi sistem). Usulan itu **hanya kandidat**: yang memutuskan anggota.

## Dua lembar yang diisi

**1. `data/annotation/pemetaan_label.csv`**: 396 label unik (72 teknologi, 272 skill, 52 peran).

| Kolom | Isi |
| --- | --- |
| `label_asli`, `jumlah`, `contoh_entri` | Label kalian, berapa kali dipakai, dan contoh entri (cek teksnya di CSV sumber) |
| `usulan`, `kandidat_lain`, `dasar_usulan` | Saran skrip. `nama baku` / `alias di kamus` sudah diisi otomatis ke `keputusan` |
| **`keputusan`** | **Diisi anggota**, lihat aturan di bawah |
| `catatan_keputusan` | Opsional: alasan bila ragu |

Isi `keputusan` dengan salah satu:

- **Nama baku** dari `resource/dictionaries/technology.csv`, `skill.csv`, atau `jobrole.csv`
  (kolom `name`). Satu label boleh menjadi beberapa nama, dipisah `;`, misalnya
  `Pengembangan frontend dan backend` → `Pengembangan Frontend;Pengembangan Backend`.
- **`BARU`**: entitas benar tetapi tidak ada di kamus (misalnya `Clojure`, `Akuntansi`). Label akan
  dipindah ke `catatan` sebagai `BARU: <label>` dan dihitung sebagai celah kamus, bukan galat sistem.
  Pakai `BARU: nama lain` bila ingin menulis nama yang lebih rapi.
- **`BUANG`**: bukan kebutuhan kerja TI atau terlalu umum untuk dilabeli (misalnya
  `Kunjungan ke pelanggan`).
- Khusus peran: **`Unknown`** bila label peran tidak cocok dengan 23 peran kamus.

Yang sudah terisi otomatis boleh diubah. Contohnya, alias kamus memetakan `Spring Framework` ke
`Spring Boot` dan `ASP.NET MVC` ke `.NET`. Kalau menurut kalian salah, tulis keputusan lain.

**2. `data/annotation/cek_peran_tebakan.csv`**: 50 entri tanpa judul yang perannya kalian tebak dari
tugas. Pedoman anotasi: peran hanya diisi bila **tertulis eksplisit**, selain itu `Unknown`.
Isi `keputusan` dengan `Unknown` atau `pertahankan` (bila teks memang menyebut perannya). Kolom
`petunjuk` hanya menandai apakah ada kata peran (developer, engineer, analis, …) di teks.

## Status (12 Des 2026): semua keputusan sudah berisi usulan

Claude mengisi 281 keputusan yang kosong dan menandainya `diisi Claude, perlu diverifikasi` di
`catatan_keputusan`; ke-50 peran tebakan diisi `Unknown` (ditetapkan Agil, 12 Des 2026, sesuai
pedoman, sebelum skor dihitung; lembar peran tidak perlu diverifikasi lagi). Rinciannya di
`docs/perlakuan/32-2026-12-12-pemetaan-anotasi-bahasa-natural.md`. Tugas anggota sekarang
**memverifikasi**: baca baris bertanda itu, ubah `keputusan` yang tidak disetujui, dan biarkan yang
disetujui. Hasil sementara ada di `data/annotation/anotasi_final_usulan.csv`.

## Pembagian kerja yang disarankan

Per jenis supaya keputusan konsisten: satu orang memverifikasi teknologi + peran (≈ 60 baris)
dan lembar peran tebakan, empat orang membagi 227 baris skill bertanda `diisi Claude`. Keputusan yang ragu ditandai di
`catatan_keputusan` dan dibahas bersama.

## Setelah terisi

```powershell
.venv\Scripts\python.exe scripts\pemetaan_anotasi.py terapkan
```

(Tanpa `--keluaran`, hasil ditulis ke `anotasi_final.csv`, berkas gold yang dipakai skor. Jalankan
ini hanya setelah verifikasi selesai.) Skrip menolak jalan bila ada `keputusan` kosong atau nama yang bukan nama baku (daftar masalahnya
dicetak). Bila lolos, hasilnya `data/annotation/anotasi_final.csv` berformat `A;B` dan langsung
divalidasi dengan `rsbp eval-validate`. Lanjutkan dengan `scripts\minggu2.ps1 -Final`.

## Yang harus ditulis di laporan

- Anotasi dilakukan **satu kali per entri** (bukan anotasi silang dua orang), jadi kesepakatan
  antar-anotator tidak dihitung, kecuali sebagian entri diisi ulang oleh anggota lain.
- Label ditulis bebas lalu dipetakan ke nama baku: kandidat dari skrip pencocokan string, keputusan
  diusulkan Claude, lalu diverifikasi anggota. Sebutkan jumlah label `BARU` dan `BUANG` serta
  berapa usulan yang diubah anggota.
- Bila pengisian awal dibantu alat lain (misalnya AI), sebutkan juga.

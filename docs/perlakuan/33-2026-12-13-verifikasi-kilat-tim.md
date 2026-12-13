# 33 — Verifikasi kilat oleh tim (13 Des 2026)

## Permintaan

Agil memilih jalur "verifikasi kilat tim" untuk butir yang membutuhkan data manusia: usulan
pemetaan dicek anggota, kesepakatan antar-anotator dihitung dari satu anotator kedua pada 20 entri,
dan kewajaran dinilai satu penilai TI. Agil juga minta daftar yang perlu dicek dikirim langsung
sehingga tidak perlu membuka kode.

## Yang dikerjakan

| Langkah | Hasil |
| --- | --- |
| Perintah baru di `scripts/pemetaan_anotasi.py` | `bagi-verifikasi`, `gabung-verifikasi`, `sampel-kedua`. `bagi-verifikasi` dan `sampel-kedua` tidak menimpa lembar yang sudah ada tanpa `--force` |
| Lembar verifikasi | `data/annotation/verifikasi/verifikasi_{Agil,Andie,Pradipta,Hisyam,Maulana}.csv`: 54, 57, 57, 57, 56 baris (281 = semua baris bertanda `diisi Claude`) |
| Daftar untuk dibaca | `docs/evaluasi/verifikasi-pemetaan.md` (tabel per anggota: label, usulan, alasan, kandidat lain) |
| Sampel anotator kedua | `data/annotation/anotasi_kedua.csv`: 20 entri, 5 per split × korpus, seed 42, kolom label kosong |
| Pesan siap kirim | `docs/evaluasi/pesan-verifikasi-kilat.md` |
| Panduan | `docs/evaluasi/pemetaan-label.md`: bagian verifikasi kilat dan urutan perintah setelah terisi |
| Lembar Excel | `scripts/lembar_excel.py`: `ke-excel` membuat `data/annotation/excel/*.xlsx` (5 verifikasi, anotasi kedua, kewajaran) dengan tab Petunjuk/Isian/Kamus, kolom isian kuning, dan daftar pilihan; `dari-excel` menyalin isian yang kembali ke CSV kerja. Excel hanya alat kirim, jadi alur CSV tidak berubah |
| Tes | 2 tes Excel (`tests/test_lembar_excel.py`) dan 3 tes baru di `tests/test_pemetaan_anotasi.py` (baris yang sudah diputuskan tidak ikut dibagi; gabung menolak `cek` kosong/salah tanpa menulis apa pun; gabung mencatat siapa yang memverifikasi dan apa yang diubah) |

## Rancangan

- Skill diurutkan per usulan sebelum dibagi, supaya label dengan keputusan yang sama diperiksa
  orang yang sama dan keputusannya konsisten.
- `gabung-verifikasi` mengganti `catatan_keputusan` menjadi `diverifikasi <Nama>` atau
  `diubah <Nama> (usulan: ...)`, sehingga jumlah usulan yang diubah anggota bisa dilaporkan.
- Kesepakatan dihitung dengan `rsbp eval-agreement --a anotasi_final.csv --b anotasi_kedua.csv`;
  fungsi `agreement` hanya membandingkan entri yang ada di kedua berkas (20 entri).
- Skema anotasi silang lima anggota (perlakuan 20, `data/annotation/anotasi_silang/`) diganti
  skema ini; berkasnya tidak dihapus.

## Hasil yang sudah kembali

- **Verifikasi Agil** (54 baris, teknologi + peran): 47 usulan diterima. Perubahan: Administrator
  Website → Web Developer, Petugas Pemeriksa Kualitas → QA Engineer (Agil menulis "Software
  Tester", pola judul QA Engineer), dan empat peran di luar kamus dicatat `BARU` (Manajer Risiko,
  Technical Writer, Spesialis SEO, Senior IT). Desainer Multimedia sempat diubah ke UI/UX Designer,
  lalu dikembalikan ke Unknown. Keenam label yang berubah ada di entri tanpa judul, yang menurut
  pedoman tetap Unknown, jadi gold peran tidak berubah.
- **Anotasi kedua** (20 entri) diisi **Agil**. Agil juga ikut mengisi CSV tim dan memverifikasi
  pemetaan peran, jadi anotator kedua tidak sepenuhnya independen; kesepakatan bisa sedikit lebih
  tinggi dari yang sebenarnya dan harus dilaporkan begitu. Dua penyesuaian ke pedoman, disetujui
  Agil dan dicatat di kolom `catatan`: "Microsoft Power BI" dibakukan menjadi Power BI
  (JST-82338630-S17), dan peran 8 entri tanpa judul diubah menjadi Unknown (MEN-S0012, MEN-S0037,
  MEN-S0050, MEN-S0085, MEN-S0102, MEN-S0518, MEN-S0603, MEN-S0680), sama dengan aturan di gold.
  Validasi: 0 nama di luar kamus.

## Belum dikerjakan (menunggu manusia)

- Pengisian kolom `cek` oleh Andie, Pradipta, Hisyam, dan Maulana; penilaian kewajaran oleh
  penilai TI.
- Setelah itu: `gabung-verifikasi`, `terapkan`, `eval-agreement`, `minggu2.ps1 -Final`, tabel bab,
  dan analisis galat.

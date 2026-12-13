# Pesan siap kirim: verifikasi kilat (13 Des 2026)

Lampirkan berkas Excel dari `data/annotation/excel/` (dibuat `scripts\lembar_excel.py ke-excel`):
`verifikasi_<Nama>.xlsx` ke tiap anggota, `anotasi_kedua.xlsx` ke anotator kedua, dan
`kewajaran_penilai1.xlsx` ke penilai TI. Setiap berkas punya tab Petunjuk, Isian (kolom kuning
diisi), dan Kamus.

## 1. Untuk grup tim

> Halo semua, anotasi 100 entri kita masih berupa label bebas, sedangkan skor hanya menghitung nama
> baku kamus. Semua label sudah diberi usulan nama baku. Tinggal dicek, ±15 menit per orang:
>
> - **Agil**: `verifikasi_Agil.xlsx` (teknologi + peran, 54 baris)
> - **Andie**: `verifikasi_Andie.xlsx` (skill, 57 baris)
> - **Pradipta**: `verifikasi_Pradipta.xlsx` (skill, 57 baris)
> - **Hisyam**: `verifikasi_Hisyam.xlsx` (skill, 57 baris)
> - **Maulana**: `verifikasi_Maulana.xlsx` (skill, 56 baris)
>
> Caranya: buka tab **Isian**, baca `label_asli` dan `usulan`. Kalau setuju, pilih `ok` di kolom kuning
> `cek` (ada daftar pilihannya). Kalau tidak,
> pilih atau ketik keputusan pengganti: nama baku dari tab **Kamus**, `BARU`
> (entitas benar tapi belum ada di kamus), atau `BUANG` (bukan kebutuhan kerja TI). Kalau ragu,
> tulis alasannya di kolom `catatan`. Simpan dengan nama file yang sama.
>
> Satu lagi: butuh **satu orang** untuk melabeli ulang 20 entri di `anotasi_kedua.xlsx`
> (±30 menit) supaya kesepakatan antar-anotator bisa dihitung. Isi langsung dengan nama baku dari tab Kamus
> (petunjuknya ada di tab Petunjuk), jangan lihat label kita yang lama, lembar verifikasi,
> atau hasil sistem. Yang mengerjakan sebaiknya orang yang dulu **tidak** mengisi entri-entri itu.
>
> Kirim balik lembarnya ke Agil paling lambat **Senin 14 Des pagi**. Terima kasih!

## 2. Untuk penilai kewajaran (1 orang berlatar TI di luar tim)

Pakai pesan pembuka di `docs/evaluasi/kuesioner-kewajaran.md`, lampirkan
`kewajaran_penilai1.xlsx` (14 butir, ±10 menit) beserta
`reports/figures/jaringan_gabungan.png` dan `neo4j_S5.png`.

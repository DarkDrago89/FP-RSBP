# Pesan siap kirim: verifikasi kilat (13 Des 2026)

## 1. Untuk grup tim

> Halo semua, anotasi 100 entri kita masih berupa label bebas, sedangkan skor hanya menghitung nama
> baku kamus. Semua label sudah diberi usulan nama baku. Tinggal dicek, ±15 menit per orang:
>
> - **Agil**: `data/annotation/verifikasi/verifikasi_Agil.csv` (teknologi + peran, 54 baris)
> - **Andie**: `verifikasi_Andie.csv` (skill, 57 baris)
> - **Pradipta**: `verifikasi_Pradipta.csv` (skill, 57 baris)
> - **Hisyam**: `verifikasi_Hisyam.csv` (skill, 57 baris)
> - **Maulana**: `verifikasi_Maulana.csv` (skill, 56 baris)
>
> Caranya: baca `label_asli` dan `usulan`. Kalau setuju, tulis `ok` di kolom `cek`. Kalau tidak,
> tulis keputusan pengganti: nama baku dari `resource/dictionaries/*.csv` (kolom `name`), `BARU`
> (entitas benar tapi belum ada di kamus), atau `BUANG` (bukan kebutuhan kerja TI). Kalau ragu,
> tulis alasannya di kolom `catatan`. Daftar yang sama dalam bentuk tabel ada di
> `docs/evaluasi/verifikasi-pemetaan.md`.
>
> Satu lagi: butuh **satu orang** untuk melabeli ulang 20 entri di `data/annotation/anotasi_kedua.csv`
> (±30 menit) supaya kesepakatan antar-anotator bisa dihitung. Isi langsung dengan nama baku kamus
> sesuai `docs/evaluasi/pedoman-anotasi.md`, jangan lihat label kita yang lama, lembar verifikasi,
> atau hasil sistem. Yang mengerjakan sebaiknya orang yang dulu **tidak** mengisi entri-entri itu.
>
> Kirim balik lembarnya ke Agil paling lambat **Senin 14 Des pagi**. Terima kasih!

## 2. Untuk penilai kewajaran (1 orang berlatar TI di luar tim)

Pakai pesan pembuka di `docs/evaluasi/kuesioner-kewajaran.md`, lampirkan
`data/annotation/kewajaran_isian.csv` (14 butir, ±10 menit) beserta
`reports/figures/jaringan_gabungan.png` dan `neo4j_S5.png`.

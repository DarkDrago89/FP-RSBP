# 32 — Lembar pemetaan anotasi bahasa natural ke nama baku (12 Des 2026)

**Permintaan.** Tim mengirim `anotasi_lowongan_kerja_bahasa_natural.csv` (100 entri split terisi),
lalu meminta "Ya, buat lembarnya" untuk lembar pemetaan label ke nama baku, kemudian "bantu isi
lembar pemetaannya".

**Masalah.** CSV tim cocok dengan split beku (100 `entry_id`, split sama), tetapi belum bisa diskor:

| Temuan | Jumlah |
| --- | --- |
| Label berupa daftar JSON, bukan `A;B` | semua baris |
| Label teknologi yang sudah nama baku | 140 dari 166 (84%) |
| Label skill yang sudah nama baku | 77 dari 426 (18%); 252 label unik di luar kamus |
| Peran yang cocok dengan `jobrole.csv` | 20 dari 100 (sisanya istilah Indonesia, misalnya "Analis Data") |
| Peran ditebak dari tugas pada entri tanpa judul | 50; tidak ada `Unknown` |
| Entitas baru dicatat `BARU:` | 0 (Clojure, Qt, Ab Initio, IPOS ada di kolom label) |
| Isi `catatan` | 13 kalimat templat untuk 100 baris |

Skor mencocokkan nama baku persis, sehingga tanpa pemetaan F1 skill dan peran akan mendekati nol
karena perbedaan kosakata, bukan karena galat sistem.

## Yang dikerjakan

| Langkah | Hasil |
| --- | --- |
| Salinan sumber | `data/annotation/anotasi_bahasa_natural.csv`, identik byte dengan berkas tim |
| Skrip | `scripts/pemetaan_anotasi.py buat` / `terapkan` |
| Lembar pemetaan | `data/annotation/pemetaan_label.csv`: 396 label unik; 115 terisi otomatis (nama baku atau alias kamus), 281 menunggu keputusan anggota (7 teknologi, 227 skill, 47 peran) |
| Lembar peran | `data/annotation/cek_peran_tebakan.csv`: 50 entri tanpa judul; keputusan `Unknown` / `pertahankan` |
| Panduan | `docs/evaluasi/pemetaan-label.md` |
| Tes | `tests/test_pemetaan_anotasi.py` (9 tes). Total 84 tes lolos |

**Cara usulan dibuat.** Hanya dari string label anggota, tidak dari teks lowongan maupun prediksi
sistem, supaya label emas tidak tergeser ke arah keluaran sistem:

1. nama baku atau alias kamus yang persis sama → diisi ke `keputusan` (masih boleh diubah);
2. selain itu, kandidat dari kesamaan kata berbobot IDF (kata umum seperti "pengembangan" berbobot
   kecil) ditambah sinonim kecil (`pengelolaan`→`manajemen`, `database`→`basis data`), serta
   kemiripan ejaan untuk label ≥ 5 huruf; `keputusan` dikosongkan;
3. peran: kata Indonesia diterjemahkan (`pengembang`→`developer`, …) lalu dicocokkan dengan pola
   judul `jobrole.csv` sebagai himpunan kata.

`terapkan` menolak keputusan kosong atau nama yang bukan nama baku, memindahkan `BARU` ke `catatan`,
membuang `BUANG`, menetapkan `Unknown` untuk peran yang diputuskan demikian, lalu menjalankan
`validate_annotation`.

## Pengisian usulan keputusan (permintaan "bantu isi lembar pemetaannya")

Claude mengisi 281 keputusan yang kosong. Setiap baris ditandai `diisi Claude, perlu diverifikasi`
di `catatan_keputusan` beserta alasannya, sehingga terpisah dari 115 baris otomatis dari kamus.

| Jenis | Nama baku | `BARU` | `BUANG` | `Unknown` |
| --- | ---: | ---: | ---: | ---: |
| Teknologi (7) | 2 | 4 | 1 | – |
| Skill (227) | 175 | 7 | 45 | – |
| Peran (47) | 35 | – | – | 12 |

Aturan yang dipakai:

- Nama baku bila arti label sama dengan atau merupakan contoh sempit dari skill kamus; label
  gabungan ("Kolaborasi dalam analisis bisnis") dipetakan ke beberapa nama.
- `BARU` untuk kompetensi TI yang belum ada di kamus: Penulisan Query SQL, Pengelolaan Versi Kode,
  Manajemen Konfigurasi, Desain Grafis; teknologi Ab Initio, Clojure, IPOS, Qt.
- `BUANG` untuk kompetensi non-TI (penjualan, akuntansi, fotografi, kabel listrik, pemeriksaan
  barang), syarat pendidikan, dan label yang hanya mengulang teknologi di kolom teknologi.
- Peran mengikuti pola judul `jobrole.csv` (misalnya Java/PHP/.NET Developer → Backend Developer);
  peran tanpa padanan di 23 peran kamus → `Unknown`, dengan alternatif dicatat bila ada.
- Teks lowongan dibaca hanya untuk label yang ambigu; prediksi sistem tidak dilihat.

**Peran tebakan.** Ke-50 entri tanpa judul adalah kalimat Mendeley. Tidak satu pun menyebut peran
pemilik lowongan secara eksplisit (MEN-S0068 menyebut "backend developer" sebagai rekan kerja),
jadi semuanya diisi `Unknown` sesuai pedoman. Ini keputusan terbesar: 55 dari 100 gold peran
menjadi `Unknown`. **Ditetapkan Agil (12 Des 2026): "Biarkan Unknown sesuai pedoman".** Keputusan
diambil sebelum skor dihitung. Tebakan asli tetap tersimpan di kolom `gold_role_asli` lembar
`cek_peran_tebakan.csv` (42 di antaranya punya padanan peran kamus).

**Hasil.** `terapkan --keluaran data/annotation/anotasi_final_usulan.csv` lolos validasi (100 baris,
0 nama tak dikenal, 8 entitas `BARU`). Berkas sengaja tidak ditulis ke `anotasi_final.csv` supaya
skor tidak dihitung dari keputusan yang belum diverifikasi.

## Tidak dikerjakan

- **Verifikasi keputusan.** Peran tebakan sudah diputuskan (`Unknown`). Anggota meninjau baris bertanda `diisi Claude`, mengubah yang tidak
  disetujui, lalu menjalankan `terapkan` tanpa `--keluaran` untuk menulis `anotasi_final.csv`.
- **Skor belum dihitung.**
- **Kesepakatan antar-anotator tidak dapat dihitung** dari satu berkas anotasi.
- Di laporan: sebutkan bahwa pemetaan label ke nama baku diusulkan Claude dan diverifikasi anggota.

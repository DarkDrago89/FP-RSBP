# 29 — Semua tugas anggota dikerjakan per tahap rekayasa pengetahuan (12 Des 2026)

**Permintaan.** "pembagiannya tetap, tapi kamu kerjakan semuanya". Pembagian v2 (lima irisan, lima aktivitas)
tetap berlaku sebagai label dan tanggung jawab; isinya dikerjakan seluruhnya pada sesi ini.

**Tidak dikerjakan, dengan alasan.**
- **Anotasi silang** (`anotasi_<Nama>.csv`): label gold harus berasal dari dua anotator manusia. Label buatan
  mesin akan membuat precision/recall/F1 tidak sah.
- **Penilaian kewajaran** oleh reviewer IT: penilaian manusia.
- **Analisis galat**: bergantung pada `errors.csv` dari skor anotasi.

## Urutan kerja

| Tahap | Yang dikerjakan | Hasil |
| --- | --- | --- |
| Acquisition | 30 evidence non-test per irisan ditinjau (137 benar, 5 meragukan, 8 salah); alias diuji dengan konteks non-test | `docs/review/tinjauan-evidence-irisan.md`, `data/annotation/tinjauan_evidence/` |
| Representation (kamus) | `scripts/perubahan_kamus_irisan.py`: buang `data-driven`, `scalable`; `programming` sebelum `language` ditolak; `amazon web service` → AWS; skill baru Sistem CRM; 7 teknologi baru; 6 pola judul peran | Kamus beku v2: 294 teknologi, 90 skill; `check-taxonomy` lolos |
| Validation | 81 kueri uji baru (T33–T113, ≥ 2 positif + 1 negatif per peran) **ditulis sebelum aturan diubah**; harapan baru `eksplisit`/`kandidat` untuk R2 | Baseline 111/113, akhir 113/113 |
| Representation (aturan) | R3: ambang tetap kuartil atas / min 3 / 5%, kini dengan uji sensitivitas, `TODO(human)` dihapus. R4: skor jumlah lift `w·N/(f_x·f_y)` di Cypher, cermin Python, dan `jelaskan_pelengkap` (parameter `$total_entries`) — kemudian diganti NPMI lima pemicu terkuat (perlakuan 30) | `docs/review/tinjauan-aturan-inferensi.md` |
| Evaluasi (lintas Agil) | Kebijakan adjudikasi: semua perbedaan A/B didiskusikan, tidak ada yang diputuskan otomatis | `src/rsbp/evaluate.py` |
| Inferencing | Impor ulang (idempoten, versi `75bd87253a232b1d`), keutuhan 0 anomali, `rsbp infer` 113/113 dan 0 beda dengan cermin Python, jaringan dijalankan ulang | `reports/` |
| Explanation | Per irisan: semua aturan, kesimpulan janggal (otomatis + manual), 4–5 penjelasan per peran termasuk negatif, 3 gambar jalur dari Neo4j, tafsir sentralitas/komunitas | `scripts/kerja_irisan.py` → `docs/laporan/irisan/` |
| Laporan | Draf subbab per irisan; bab jaringan, skema, dan praproses diperbarui ke graf beku | `scripts/tulis_bab_irisan.py` → `docs/laporan/bab-irisan-*.md` |
| Panduan | Panduan kueri Neo4j dan panduan `rsbp explain` dibangkitkan ulang (lift, `total_entries`, label pembagian dikembalikan); Word contoh explain dibangkitkan ulang | `docs/panduan/`, `Contoh-Hasil-Explain-FP-RSBP.docx` |
| Daftar tugas | Setiap anggota: 10 butir ☑, 2 butir menunggu manusia; bagian "Status 12 Des 2026" menautkan hasilnya | `docs/tugas/*.md` |

## Dampak angka

| Ukuran | Sebelum (11 Des) | Sesudah (12 Des) |
| --- | ---: | ---: |
| Entri tanpa entitas (semua / primer) | 31,47% / 29,25% | 31,91% / 29,38% |
| Entri Unknown | 980 | 914 |
| Kueri uji | 32 (32 lolos) | 113 (113 lolos) |
| Jaringan gabungan: simpul / relasi / modularity | 346 / 10.044 / 0,242 | 354 / 10.087 / 0,249 |
| `cek_kueri_penjelasan.py` | 292 pasangan, 0 beda | 286 pasangan, 0 beda |

## Temuan yang dicatat apa adanya

- R4 lift menghilangkan hub, tetapi memunculkan **efek AJAX**: entitas langka di daftar tag panjang menjadi
  pelengkap teratas banyak peran web. Selain itu, co-occurrence dihitung untuk seluruh korpus, sehingga IT Support
  Specialist mendapat pelengkap web.
- Pola judul `solutions architect` menggeser IT Consultant ke profil data/AI (31 entri).
- Skill inti yang janggal: Kecerdasan Buatan pada Project Manager, Analisis Data pada Security Engineer.
- Komunitas berubah: soft skill kini membentuk komunitas sendiri bersama sistem enterprise; rekayasa data dan
  cloud bergabung ke klaster Data & AI.

## Verifikasi

- 71 tes unit lolos.
- Neo4j: impor dua kali idempoten, keutuhan 0 anomali, kueri uji 113/113, 0 beda dengan cermin Python.
- `cek_kueri_penjelasan.py`: 23 peran, 286 pasangan, 0 ketidakcocokan.
- Panduan kueri: 9 blok Cypher dengan 10 baris `:params` dari berkas md dijalankan (83 eksekusi, 0 gagal).
- Panduan explain: 33 perintah dan 36 tautan diperiksa (0 gagal).
- Angka bab skema sama dengan keluaran `scripts/gambar_skema.py` dari Neo4j.
- Word contoh explain: 8 halaman (render lewat Word).

**Commit.** Dipisah per fitur di cabang `integrasi-pipeline-v2`, belum di-push.

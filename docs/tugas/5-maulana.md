# Tugas 5 — Maulana: irisan Rekayasa Perangkat Lunak & Enterprise (v2)

**Peran irisan:** Software Engineer, Mobile Developer, QA Engineer, ERP Developer, IT Consultant (1.732 entri).  
**Domain milik di kamus:** Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development (skill umum) (59 teknologi, 21 skill).  
**Aturan milik:** R4 Skill pelengkap.  
**Tanggung jawab lintas:** Analisis jaringan final (`network --write-neo4j`), gambar, dan instrumen kewajaran.

Kamu punya andil di **setiap tahap**. Centang setiap butir saat selesai.

## Knowledge acquisition

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☑ | Tinjau 30 evidence acak untuk peran irisanmu di `data/processed/evidence.csv` (hanya entri dev atau di luar split). Catat salah cocok dan istilah yang terlewat. | Sab 12 Des 12.00 |
| ☑ | Usulkan perubahan kamus **hanya untuk domain milikmu** (alias, teknologi, atau skill baru) sebagai skrip idempoten seperti `scripts/perubahan_kamus_*.py`. Cek setiap alias baru dengan contoh konteksnya. | Sab 12 Des 12.00 → Pradipta |

## Knowledge representation

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☑ | Tinjau definisi peran irisanmu di `jobrole.csv`: pola judul, `priority`, `REQUIRES_DOMAIN`, `default_for_domains`. Tinjau juga subpohon domain milikmu (rantai `ISA`). `rsbp check-taxonomy` harus tetap 0 siklus dan 0 alias bentrok. | Sab 12 Des 12.00 |
| ☑ | Kodekan aturan milikmu: R4 Skill pelengkap. Perbaiki aturan `complementary` yang cenderung merekomendasikan skill generik (hub). Bandingkan bobot mentah dengan bobot ternormalisasi (lift/PMI atau `weight / sqrt(freq_x * freq_y)`), lalu buat kueri uji negatif (mis. Backend Developer tidak boleh mendapat Analisis Data sebagai pelengkap utama). | Draf Sab 12 Des, final Min 13 Des 12.00 |

## Knowledge validation

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☑ | Kasus uji: tulis kueri uji untuk **setiap peran irisanmu** di `data/annotation/kueri_uji_inferensi.csv` (minimal 2 positif dan 1 negatif per peran), dengan jawaban yang ditetapkan sebelum aturan dijalankan. | Min 13 Des 12.00 → Hisyam |
| ☑ | Verifikasi pemetaan label (menggantikan anotasi silang 5 × 40, perlakuan 33): isi kolom `cek` di `data/annotation/verifikasi/verifikasi_Maulana.csv` (skill, 56 baris) dengan `ok` atau keputusan pengganti, lihat `docs/evaluasi/pemetaan-label.md`. | Sen 14 Des pagi → Agil |
| ☑ | Analisis galat untuk entitas domain milikmu dari `reports/evaluation/errors.csv`. | Sen 14 Des 09.00 |

## Inferencing

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☑ | Jalankan semua aturan untuk peran irisanmu di Neo4j (kamus beku), dan aturan milikmu untuk semua peran. Simpan hasilnya dan tandai kesimpulan yang janggal. | Min 13 Des 18.00 |

## Explanation & justification

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☑ | Untuk setiap peran irisanmu, jalankan `rsbp explain --role "<peran>" --teks` (ringkasan) dan `rsbp explain --role "<peran>" --entity <nama> --teks` untuk minimal 3 kesimpulan berbeda aturan, termasuk satu kesimpulan negatif (mengapa *bukan*). Periksa apakah jalur penalaran dan **kalimat lowongan asli** sebagai justifikasi masuk akal, lalu catat yang janggal. | Min 13 Des 21.00 |
| ☑ | Gambar Neo4j Browser yang memperlihatkan jalur kesimpulan untuk peran irisanmu memakai kueri `graf_penjelasan_teknologi`/`_skill`/`_pelengkap` di `cypher/50-penjelasan.cypher` (tabel pendampingnya: `jelaskan_*`), beserta tafsir posisi entitas irisanmu di centrality dan komunitas. | Min 13 Des 21.00 |

## Laporan

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☑ | Subbab profil kebutuhan peran irisanmu, subbab aturan milikmu (representasi, validasi, contoh penjelasan), dan subbab tanggung jawab lintasmu. | Draf Min 13 Des 23.00, final Sen 14 Des pagi |

## Status akhir

Butir bertanda ☑ sudah dikerjakan (12–13 Des 2026). Hasilnya:

| Tahap | Hasil |
| --- | --- |
| Knowledge acquisition | Tinjauan 30 evidence dan perubahan kamus domain milik: `docs/review/tinjauan-evidence-irisan.md`, `data/annotation/tinjauan_evidence/sampel_evidence_irisan.csv`, `scripts/perubahan_kamus_irisan.py` |
| Knowledge representation | Tinjauan peran dan subpohon domain (gerbang `check-taxonomy` lolos), aturan milik: `docs/review/tinjauan-aturan-inferensi.md` |
| Knowledge validation | Kueri uji untuk setiap peran irisan di `data/annotation/kueri_uji_inferensi.csv` (113/113 lolos di Neo4j); verifikasi 56 baris pemetaan label (skill); analisis galat 61 galat entitas domain milik (`data/annotation/analisis_galat.csv`) |
| Inferencing | Semua aturan untuk peran irisan dan aturan milik untuk semua peran, beserta kesimpulan yang ditandai janggal: `docs/laporan/irisan/5-maulana.md` bagian 1–3 |
| Explanation & justification | Penjelasan per peran (ringkasan + entitas dengan aturan berbeda, termasuk negatif), gambar jalur dari Neo4j, dan tafsir sentralitas/komunitas: `docs/laporan/irisan/5-maulana.md` bagian 4–6 |
| Laporan | Draf subbab: `docs/laporan/bab-irisan-maulana.md` dan subbab validasi (verifikasi label, analisis galat) |
| Tanggung jawab lintas | `rsbp network --write-neo4j` dan `scripts/visualisasi_neo4j.py` dijalankan ulang pada graf beku; bab jaringan diperbarui. |
| Perbaikan R4 (efek AJAX) | Skor pelengkap kini jumlah NPMI lima pemicu terkuat; perbandingan 8 cara penilaian di `docs/review/tinjauan-aturan-inferensi.md`, catatan perlakuan 30 |

Status 13 Des 2026: **semua butir selesai.** Verifikasi 56 baris dan analisis 61 galat sudah masuk label emas dan bab evaluasi.

## Rujukan teknis

Perintah dan draf bab dari pembagian v1 tetap berguna sebagai rujukan: `docs/arsip/tugas-v1-per-proses/5-maulana.md`. Jadwal lengkap dan aturan bersama ada di `docs/pembagian-tugas.md`.

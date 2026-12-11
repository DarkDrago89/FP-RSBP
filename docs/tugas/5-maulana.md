# Tugas 5 — Maulana: irisan Rekayasa Perangkat Lunak & Enterprise (v2)

**Peran irisan:** Software Engineer, Mobile Developer, QA Engineer, ERP Developer, IT Consultant (1.732 entri).  
**Domain milik di kamus:** Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development (skill umum) (59 teknologi, 21 skill).  
**Aturan milik:** R4 Skill pelengkap.  
**Tanggung jawab lintas:** Analisis jaringan final (`network --write-neo4j`), gambar, dan instrumen kewajaran.

Kamu punya andil di **setiap tahap**. Centang setiap butir saat selesai.

## Knowledge acquisition

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Tinjau 30 evidence acak untuk peran irisanmu di `data/processed/evidence.csv` (hanya entri dev atau di luar split). Catat salah cocok dan istilah yang terlewat. | Sab 12 Des 12.00 |
| ☐ | Usulkan perubahan kamus **hanya untuk domain milikmu** (alias, teknologi, atau skill baru) sebagai skrip idempoten seperti `scripts/perubahan_kamus_*.py`. Cek setiap alias baru dengan contoh konteksnya. | Sab 12 Des 12.00 → Pradipta |

## Knowledge representation

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Tinjau definisi peran irisanmu di `jobrole.csv`: pola judul, `priority`, `REQUIRES_DOMAIN`, `default_for_domains`. Tinjau juga subpohon domain milikmu (rantai `ISA`). `rsbp check-taxonomy` harus tetap 0 siklus dan 0 alias bentrok. | Sab 12 Des 12.00 |
| ☐ | Kodekan aturan milikmu: R4 Skill pelengkap. Perbaiki aturan `complementary` yang cenderung merekomendasikan skill generik (hub). Bandingkan bobot mentah dengan bobot ternormalisasi (lift/PMI atau `weight / sqrt(freq_x * freq_y)`), lalu buat kueri uji negatif (mis. Backend Developer tidak boleh mendapat Analisis Data sebagai pelengkap utama). | Draf Sab 12 Des, final Min 13 Des 12.00 |

## Knowledge validation

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Kasus uji: tulis kueri uji untuk **setiap peran irisanmu** di `data/annotation/kueri_uji_inferensi.csv` (minimal 2 positif dan 1 negatif per peran), dengan jawaban yang ditetapkan sebelum aturan dijalankan. | Min 13 Des 12.00 → Hisyam |
| ☐ | Anotasi silang: isi `data/annotation/anotasi_silang/anotasi_Maulana.csv` (40 entri, 20 sebagai anotator A dan 20 sebagai B) mengikuti `docs/evaluasi/pedoman-anotasi.md`, tanpa melihat prediksi sistem atau lembar anggota lain. | Min 13 Des 12.00 → Agil |
| ☐ | Analisis galat untuk entitas domain milikmu dari `reports/evaluation/errors.csv`. | Sen 14 Des 09.00 |

## Inferencing

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Jalankan semua aturan untuk peran irisanmu di Neo4j (kamus beku), dan aturan milikmu untuk semua peran. Simpan hasilnya dan tandai kesimpulan yang janggal. | Min 13 Des 18.00 |

## Explanation & justification

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Untuk setiap peran irisanmu, jalankan `rsbp explain --role "<peran>" --teks` (ringkasan) dan `rsbp explain --role "<peran>" --entity <nama> --teks` untuk minimal 3 kesimpulan berbeda aturan, termasuk satu kesimpulan negatif (mengapa *bukan*). Periksa apakah jalur penalaran dan **kalimat lowongan asli** sebagai justifikasi masuk akal, lalu catat yang janggal. | Min 13 Des 21.00 |
| ☐ | Gambar Neo4j Browser yang memperlihatkan jalur kesimpulan untuk peran irisanmu memakai kueri `graf_penjelasan_teknologi`/`_skill`/`_pelengkap` di `cypher/50-penjelasan.cypher` (tabel pendampingnya: `jelaskan_*`), beserta tafsir posisi entitas irisanmu di centrality dan komunitas. | Min 13 Des 21.00 |

## Laporan

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Subbab profil kebutuhan peran irisanmu, subbab aturan milikmu (representasi, validasi, contoh penjelasan), dan subbab tanggung jawab lintasmu. | Draf Min 13 Des 23.00, final Sen 14 Des pagi |

## Rujukan teknis

Perintah dan draf bab dari pembagian v1 tetap berguna sebagai rujukan: `docs/arsip/tugas-v1-per-proses/5-maulana.md`. Jadwal lengkap dan aturan bersama ada di `docs/pembagian-tugas.md`.

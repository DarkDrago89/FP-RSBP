# Tugas 5 — Maulana: irisan Rekayasa Perangkat Lunak & Enterprise (v2)

**Peran irisan:** Software Engineer, Mobile Developer, QA Engineer, ERP Developer, IT Consultant (1.732 entri).  
**Domain milik di kamus:** Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development (skill umum) (59 teknologi, 21 skill).  
**Aturan milik:** R4 Skill pelengkap.  
**Tanggung jawab lintas:** Analisis jaringan final (`network --write-neo4j`), gambar, dan instrumen kewajaran.

Kamu punya andil di **setiap tahap**. Centang setiap butir saat selesai.

## Akuisisi pengetahuan

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Tinjau 30 evidence acak untuk peran irisanmu di `data/processed/evidence.csv` (hanya entri dev atau di luar split). Catat salah cocok dan istilah yang terlewat. | Sab 12 Des 12.00 |
| ☐ | Usulkan perubahan kamus **hanya untuk domain milikmu** (alias, teknologi, atau skill baru) sebagai skrip idempoten seperti `scripts/perubahan_kamus_*.py`. Cek setiap alias baru dengan contoh konteksnya. | Sab 12 Des 12.00 → Pradipta |

## Representasi

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Tinjau definisi peran irisanmu di `jobrole.csv`: pola judul, `priority`, `REQUIRES_DOMAIN`, `default_for_domains`. | Sab 12 Des 12.00 |
| ☐ | Tinjau subpohon domain milikmu (rantai `ISA`, kategori level 3). `rsbp check-taxonomy` harus tetap 0 siklus dan 0 alias bentrok. | Sab 12 Des 12.00 |

## Pembentukan rule

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Aturan milikmu: R4 Skill pelengkap. Perbaiki aturan `complementary` yang cenderung merekomendasikan skill generik (hub). Bandingkan bobot mentah dengan bobot ternormalisasi (lift/PMI atau `weight / sqrt(freq_x * freq_y)`), lalu buat kueri uji negatif (mis. Backend Developer tidak boleh mendapat Analisis Data sebagai pelengkap utama). | Draf Sab 12 Des, final Min 13 Des 12.00 |
| ☐ | Tulis kueri uji untuk **setiap peran irisanmu** di `data/annotation/kueri_uji_inferensi.csv`: minimal 2 positif dan 1 negatif per peran, dengan jawaban yang ditetapkan sebelum aturan dijalankan. | Min 13 Des 12.00 → Hisyam |

## Inferensi & kueri

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Jalankan keempat aturan inferensi untuk peran irisanmu di Neo4j (kamus beku). Simpan hasilnya dan tandai hasil yang janggal. | Min 13 Des 18.00 |

## Visualisasi & analisis

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Minimal satu gambar Neo4j Browser/Bloom per anggota untuk peran irisanmu, misalnya kueri S2 di `cypher/40-visualisasi.cypher` dengan nama peranmu. | Min 13 Des 18.00 |
| ☐ | Tafsirkan posisi entitas irisanmu di centrality dan komunitas (`reports/network/`). | Min 13 Des 21.00 |

## Evaluasi

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Anotasi silang: isi `data/annotation/anotasi_silang/anotasi_Maulana.csv` (40 entri, 20 sebagai anotator A dan 20 sebagai B) mengikuti `docs/evaluasi/pedoman-anotasi.md`, tanpa melihat prediksi sistem atau lembar anggota lain. | Min 13 Des 12.00 → Agil |
| ☐ | Analisis galat untuk entitas domain milikmu dari `reports/evaluation/errors.csv`. | Sen 14 Des 09.00 |

## Laporan

| Selesai | Tugas | Tenggat |
| :---: | --- | --- |
| ☐ | Subbab profil kebutuhan peran irisanmu, subbab aturan milikmu, dan subbab tanggung jawab lintasmu. | Draf Min 13 Des 23.00, final Sen 14 Des pagi |

## Rujukan teknis

Perintah dan draf bab dari pembagian v1 tetap berguna sebagai rujukan: `docs/arsip/tugas-v1-per-proses/5-maulana.md`. Jadwal lengkap dan aturan bersama ada di `docs/pembagian-tugas.md`.

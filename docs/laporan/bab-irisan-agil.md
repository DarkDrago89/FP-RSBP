# Draf subbab irisan Data & Bisnis (Agil)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/1-agil.md](irisan/1-agil.md).

## Profil kebutuhan peran irisan Data & Bisnis

**Data Analyst** ditetapkan pada 1.812 entri (17 di korpus primer): 1.704 dari judul, 2 dari sebutan di kalimat, dan 106 dari domain dominan. Peran ini membutuhkan domain Data Analytics dan Database. Skill intinya (frekuensi ≥ 21 dan proporsi ≥ 5%) adalah Analisis Data (444), Statistika (191), Komunikasi (148), Pelaporan Data (143), Visualisasi Data (127) dan Kerja Sama Tim (125). Teknologi yang paling sering disebut bersama peran ini: Microsoft Excel (150), SQL (142), Power BI (88), Tableau (76) dan Looker Studio (22); total 23 teknologi eksplisit dan 13 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Matplotlib, Google Sheets dan Metabase.

**Business Analyst** ditetapkan pada 75 entri (13 di korpus primer): 54 dari judul, 2 dari sebutan di kalimat, dan 19 dari domain dominan. Peran ini membutuhkan domain Business Analysis dan Project Management. Skill intinya (frekuensi ≥ 6 dan proporsi ≥ 5%) adalah Analisis Bisnis (20), Analisis Kebutuhan (19), Komunikasi (11), Analisis Proses Bisnis (10), Kerja Sama Tim (8), Manajemen Proyek (7), Metodologi Agile (7), Analisis Data (6), Bahasa Inggris (6), Pemodelan Sistem (6) dan Sistem ERP (6). Teknologi yang paling sering disebut bersama peran ini: Jira (4); total 1 teknologi eksplisit dan 8 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Arsitektur Perangkat Lunak, Statistika dan Microsoft Excel.

**Project Manager** ditetapkan pada 68 entri (5 di korpus primer): 53 dari judul, 3 dari sebutan di kalimat, dan 12 dari domain dominan. Peran ini membutuhkan domain Business Analysis dan Project Management. Skill intinya (frekuensi ≥ 5 dan proporsi ≥ 5%) adalah Manajemen Proyek (14), Metodologi Agile (14), Komunikasi (11), Kecerdasan Buatan (7), Pengembangan Perangkat Lunak (7), Kepemimpinan (5), Kerja Sama Tim (5) dan Pemecahan Masalah (5). Teknologi yang paling sering disebut bersama peran ini: Jira (1) dan Confluence (1); total 2 teknologi eksplisit dan 7 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): CSS, HTML dan MySQL.

**Data Annotator** ditetapkan pada 16 entri (0 di korpus primer): 16 dari judul, 0 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Machine Learning & AI. Skill intinya (frekuensi ≥ 6 dan proporsi ≥ 5%) adalah Anotasi Data (6) dan Kecerdasan Buatan (6). Tidak ada teknologi eksplisit; 25 teknologi hanya kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Machine Learning, Hugging Face dan Generative AI.

*Catatan: peran ini hanya 16 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

## Aturan R3 Skill inti

**Representasi.** Skill inti adalah skill yang frekuensi `REQUIRES_SKILL`-nya mencapai ambang absolut **dan** proporsinya terhadap jumlah entri peran mencapai ambang relatif (kueri `core_skill` di `cypher/10-inferensi.cypher`). Ambang dihitung per peran oleh `core_skill_threshold()`: frekuensi minimal = kuartil atas frekuensi skill peran itu, tetapi tidak kurang dari 3, dan proporsi minimal 5%.

**Alasan desain.** Uji sensitivitas (`docs/review/tinjauan-aturan-inferensi.md`) menunjukkan kuartil 0,70 dan 0,75 memberi skill inti yang identik untuk ke-23 peran (131 skill), sehingga ambang berada di wilayah stabil. Kuartil 0,80 memotong peran yang distribusinya datar (DevOps 13 → 7). Pada peran besar, proporsi yang menentukan (4% → 162, 6% → 106 skill). Batas minimal 5 membuang skill yang jelas inti pada peran kecil (Security Engineer tinggal 2).

**Validasi.** 33 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 33 dari 33 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T23, T28, T52, T57, T68.

**Contoh penjelasan.**

- *Mengapa Visualisasi Data (Skill) terkait peran Data Analyst?* R3 Skill inti ✓: Visualisasi Data muncul di 127 dari 1812 entri Data Analyst (7,0%), memenuhi ambang frekuensi ≥ 21 dan proporsi ≥ 5,0%, sehingga menjadi skill inti.
  Kalimat bukti (`GLI-799667ce-T`, tambahan): “['Perangkat Lunak **Visualisasi Data**', 'Google Sheets', 'Manajemen Database Sql Server', 'Microsoft Excel', 'Power BI']”
- *Mengapa Debugging (Skill) terkait peran Data Analyst?* R3 Skill inti ✗: Debugging bukan skill inti Data Analyst: frekuensi 0 < 21 dan proporsi 0,0% < 5,0%.

## Validasi: verifikasi label dan analisis galat

Agil memverifikasi 54 baris pemetaan label (teknologi + peran) ke nama baku kamus dan menganalisis 60 galat ekstraksi pada entitas domain atau peran miliknya (24 di split uji). Galat terbanyak berupa skill yang tidak disebut eksplisit (29), terutama soft skill seperti Komunikasi (6) dan Kerja Sama Tim (3) yang disimpulkan dari tugas, serta Visualisasi Data yang disimpulkan dari Power BI atau Tableau. Salah cocok ada 10, misalnya "Data Analyst" tertangkap pada "Cost Data Analyst" yang tugasnya perencanaan anggaran. Rekap seluruh anggota ada di subbab 3.8.

## Tanggung jawab lintas: Koordinator evaluasi

- Split evaluasi beku: 100 entri (60 dev, 40 test) di `data/annotation/split.csv`; tidak dibuat ulang dan tidak dipakai untuk menyetel kamus atau ambang.
- Anotasi: tim melabeli 100 entri dengan frasa bebas; 396 label unik dipetakan ke nama baku (115 langsung cocok, 281 diverifikasi kelima anggota, 18 diubah) menjadi label emas `data/annotation/anotasi_final.csv`.
- Kesepakatan (`eval-agreement`): 20 entri sampel dilabeli ulang oleh anotator kedua; F1 berpasangan technology 0,936, skill 0,641, peran 0,824.
- Skor (`eval-score`): precision/recall/F1 per jenis entitas, micro-average, per korpus (primer/tambahan), dan interval kepercayaan bootstrap 95% (1000 ulangan, seed 42, resampling per entri). Pada split uji micro-F1 0,685 (CI 0,573–0,757), technology 0,977, skill 0,525; korpus primer saja 0,444. Tabel lengkap di subbab 3.8.

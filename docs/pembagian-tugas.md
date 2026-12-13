# Pembagian Tugas FP-RSBP — v2 (per irisan pengetahuan)

Diperbarui 11 Desember 2026 (tenggat akhir Senin 14 Desember) menindaklanjuti masukan dosen (8 Des): *setiap anggota harus punya andil di setiap tahap, dari knowledge acquisition hingga visualization*. Pembagian v1 (satu orang satu proses) diarsipkan di `docs/arsip/`.

## Prinsip

1. **Lima aktivitas rekayasa pengetahuan untuk setiap orang.** Mengikuti slide dosen, setiap anggota punya andil di *knowledge acquisition*, *knowledge representation*, *knowledge validation*, *inferencing*, dan *explanation & justification*, ditambah laporan.
2. **Irisan vertikal.** Ke-23 JobRole dibagi ke lima irisan, dan setiap anggota membawa irisannya melewati kelima aktivitas itu.
3. **Satu aturan per orang.** Empat aturan inferensi ditambah aturan penetapan JobRole menjadi lima aturan. Pemiliknya mengodekan (representation), menguji (validation), menjalankan (inferencing), dan menjelaskan (explanation) aturan itu.
4. **Kepemilikan kamus per domain.** Setiap domain level 2 punya satu pemilik, jadi perubahan kamus tidak saling tabrak. Berkas kamus tetap satu dan digabung oleh Pradipta.
5. **Validasi bersama.** Setiap anggota menulis kasus uji untuk perannya, memverifikasi seperlima lembar pemetaan label (54–57 baris per orang), dan menganalisis galat untuk domain miliknya.
6. **Tanggung jawab lintas** (integrator) tetap ada supaya pipeline utuh, tetapi bukan satu-satunya tugas siapa pun.

## Lima aktivitas rekayasa pengetahuan

| Aktivitas | Arti (slide dosen) | Wujud di proyek ini |
| --- | --- | --- |
| Knowledge acquisition | Memperoleh pengetahuan dari sumber data (iklan lowongan) dan manusia | Korpus lowongan, tinjauan evidence, usulan kamus |
| Knowledge representation | Memetakan dan mengodekan pengetahuan ke basis pengetahuan: kamus, taksonomi, peran, aturan | `domain/skill/technology/jobrole.csv`, taksonomi `ISA`, aturan Cypher dan aturan peran |
| Knowledge validation | Memeriksa pengetahuan dengan kasus uji hingga kualitasnya memadai | Kueri uji inferensi (positif + negatif), anotasi silang dan skor P/R/F1, `check-taxonomy`, cek keutuhan graf |
| Inferencing | Menjalankan aturan agar sistem menghasilkan kesimpulan atau saran | Lima aturan di Neo4j: pewarisan domain, teknologi implisit, skill inti, skill pelengkap, penetapan peran |
| Explanation & justification | Menunjukkan bagaimana kesimpulan dicapai dari basis pengetahuan | `rsbp explain`: jalur `ISA*`, status eksplisit/kandidat, frekuensi dan proporsi terhadap ambang, pemicu pelengkap, metode penetapan peran, dan kalimat lowongan asli bertanda `[[...]]`; `cypher/50-penjelasan.cypher` untuk gambar Neo4j |

## Irisan per anggota

| Anggota | Irisan | Peran (JobRole) | Entri | Domain milik (kamus) | Kamus tech/skill | Aturan milik |
| --- | --- | --- | ---: | --- | ---: | --- |
| 1. Agil | Data & Bisnis | Data Analyst, Business Analyst, Project Manager, Data Annotator | 1.967 | Data Analytics, Business Analysis, Project Management, Professional Skills (+ Office Tool) | 32 / 26 | R3 Skill inti |
| 2. Andie | Web & Desain | Backend Developer, Frontend Developer, Full Stack Developer, Web Developer, UI/UX Designer | 2.303 | Backend, Frontend, UI/UX Design | 74 / 9 | R1 Pewarisan domain |
| 3. Pradipta | Data Engineering & AI | Data Engineer, Data Scientist, AI/ML Engineer, Database Administrator | 2.445 | Data Engineering, Machine Learning & AI, Database | 61 / 19 | R5 Penetapan JobRole |
| 4. Hisyam | Infrastruktur & Keamanan | DevOps Engineer, Cloud Engineer, Security Engineer, Network & System Administrator, IT Support Specialist | 283 | DevOps, Cloud Computing, Networking & System Administration, Cybersecurity, IT Support | 61 / 14 | R2 Teknologi implisit |
| 5. Maulana | Rekayasa Perangkat Lunak & Enterprise | Software Engineer, Mobile Developer, QA Engineer, ERP Developer, IT Consultant | 1.732 | Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development (skill umum) | 59 / 21 | R4 Skill pelengkap |

*Entri* = jumlah entri korpus yang ditetapkan ke peran irisan (graf integrasi 11 Des; 980 entri lainnya `Unknown`). Irisan Infrastruktur & Keamanan berentri paling sedikit, tetapi berisi lima peran yang datanya jarang. Di peran seperti itu, celah kamus dan ambang aturan paling sulit, dan irisan ini juga memegang Neo4j.

## Matriks andil per aktivitas

| Aktivitas | Agil | Andie | Pradipta | Hisyam | Maulana |
| --- | --- | --- | --- | --- | --- |
| **Knowledge acquisition** | Evidence + kamus domain Data Analytics, Business Analysis… | Evidence + kamus domain Backend, Frontend… | Evidence + kamus domain Data Engineering, Machine Learning & AI… | Evidence + kamus domain DevOps, Cloud Computing… | Evidence + kamus domain Programming Language, Mobile Development… |
| **Knowledge representation** | Definisi 4 peran, subpohon domain, **R3 Skill inti** dikodekan | Definisi 5 peran, subpohon domain, **R1 Pewarisan domain** dikodekan | Definisi 4 peran, subpohon domain, **R5 Penetapan JobRole** dikodekan | Definisi 5 peran, subpohon domain, **R2 Teknologi implisit** dikodekan | Definisi 5 peran, subpohon domain, **R4 Skill pelengkap** dikodekan |
| **Knowledge validation** | Kueri uji per peran, verifikasi label (54 baris), analisis galat | Kueri uji per peran, verifikasi label (57 baris), analisis galat | Kueri uji per peran, verifikasi label (57 baris), analisis galat | Kueri uji per peran, verifikasi label (57 baris), analisis galat | Kueri uji per peran, verifikasi label (56 baris), analisis galat |
| **Inferencing** | Semua aturan untuk peran irisan + aturan milik untuk semua peran | Semua aturan untuk peran irisan + aturan milik untuk semua peran | Semua aturan untuk peran irisan + aturan milik untuk semua peran | Semua aturan untuk peran irisan + aturan milik untuk semua peran | Semua aturan untuk peran irisan + aturan milik untuk semua peran |
| **Explanation & justification** | `rsbp explain` untuk peran irisan: jalur penalaran + kalimat bukti, gambar Neo4j | `rsbp explain` untuk peran irisan: jalur penalaran + kalimat bukti, gambar Neo4j | `rsbp explain` untuk peran irisan: jalur penalaran + kalimat bukti, gambar Neo4j | `rsbp explain` untuk peran irisan: jalur penalaran + kalimat bukti, gambar Neo4j | `rsbp explain` untuk peran irisan: jalur penalaran + kalimat bukti, gambar Neo4j |
| **Laporan** | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik |

## Tanggung jawab lintas (integrator)

| Anggota | Tanggung jawab |
| --- | --- |
| Agil | Koordinator evaluasi: split beku, lembar verifikasi label, anotasi kedua 20 entri, `eval-agreement`, `eval-score`. |
| Andie | Penjaga taksonomi: `rsbp check-taxonomy` wajib hijau sebelum kamus dibekukan. |
| Pradipta | Penggabung dan pembeku kamus (`kamus-v2-final`) serta ekstraksi final. |
| Hisyam | Neo4j: impor final, cek keutuhan, menjalankan kueri uji semua anggota. |
| Maulana | Analisis jaringan final (`network --write-neo4j`), gambar, dan instrumen kewajaran. |

## Jadwal

| Tanggal | Tahap | Keluaran | Dari → ke |
| --- | --- | --- | --- |
| Jum 11 Des (malam) | Persiapan + mulai akuisisi | Gabungkan hasil folder FP, FP-Andie, dan FP-Maulana ke repo `FP-RSBP`; bagikan dokumen dan lembar anotasi; mulai tinjau evidence | Agil → semua |
| Sab 12 Des s.d. 12.00 | Acquisition + representasi peran | Tinjauan evidence, usulan kamus domain milik, tinjauan definisi peran | Semua → Pradipta |
| Sab 12 Des siang–malam | Representasi (draf aturan) + validasi (anotasi) | Definisi, parameter, dan Cypher aturan milik; anotasi 100 entri split oleh tim; lembar kewajaran dikirim ke penilai | Semua |
| Sab 12 Des 20.00 | Pembekuan | `kamus-v2-final` + ekstraksi (Pradipta), `check-taxonomy` (Andie), impor Neo4j final (Hisyam) | Semua |
| Min 13 Des s.d. 12.00 | Representasi final + validasi | Aturan milik dan kueri uji per peran; lembar verifikasi label (54–57 baris per orang) | Kueri → Hisyam; verifikasi → Agil |
| Min 13 Des 13.00–21.00 | Inferencing + explanation + skor | Kueri uji semua (Hisyam), jaringan final (Maulana), gambar per peran (semua), kesepakatan + skor (Agil) | Semua |
| Min 13 Des 23.00 | Draf laporan | Subbab irisan dan aturan masuk ke dokumen laporan | Semua → Agil |
| Sen 14 Des pagi | Finalisasi + pengumpulan | Analisis galat, hasil kewajaran (bila penilai sudah menjawab), penyuntingan akhir, pengumpulan | Semua |

**Tenggat akhir: Senin 14 Desember 2026.** Pembentukan rule dimulai Sabtu sebagai draf. Definisi, parameter, dan Cypher tidak bergantung pada kamus beku. Hanya jawaban kueri uji yang menunggu kamus final (Sabtu 20.00).

## Verifikasi label (pengganti anotasi silang, 13 Des)

Tim menganotasi 100 entri split dengan label bebas. Supaya bisa dinilai, setiap label dipetakan ke
nama baku kamus, lalu usulan pemetaan itu diverifikasi. Barisnya dibagi rata ke lima anggota (skill
diurutkan per usulan sebelum dibagi, jadi keputusan yang sama diperiksa orang yang sama):

| Anggota | Lembar | Isi | Baris |
| --- | --- | --- | ---: |
| Agil | `verifikasi_Agil.xlsx` | teknologi + peran | 54 |
| Andie | `verifikasi_Andie.xlsx` | skill | 57 |
| Pradipta | `verifikasi_Pradipta.xlsx` | skill | 57 |
| Hisyam | `verifikasi_Hisyam.xlsx` | skill | 57 |
| Maulana | `verifikasi_Maulana.xlsx` | skill | 56 |

Kesepakatan antar-anotator dihitung dari 20 entri sampel (5 per split × korpus, seed 42) yang
dilabeli ulang oleh Agil (`data/annotation/anotasi_kedua.csv`).

**Keterbatasan yang harus dilaporkan.** Anotasi utama dilakukan sekali per entri, dan anotator
kedua juga ikut anotasi awal serta menyusun aturan, jadi kesepakatan bisa sedikit lebih tinggi dari
yang sebenarnya. Mitigasinya: anotasi dikerjakan tanpa melihat prediksi sistem, perbedaan aturan
(peran pada entri tanpa judul) disamakan ke pedoman sebelum dihitung, dan split test tidak pernah
dipakai untuk menyetel aturan.

## Status akhir per tahapan (13 Des 2026)

Setiap anggota mengerjakan bagian yang sama di setiap tahapan: dua butir akuisisi, dua butir
representasi, tiga butir validasi, satu butir inferensi, dua butir penjelasan, dan satu butir
laporan (rinciannya di `docs/tugas/`). Semua butir sudah selesai.

| Tahapan | Agil | Andie | Pradipta | Hisyam | Maulana |
| --- | --- | --- | --- | --- | --- |
| Knowledge acquisition | ✓ 30 evidence + kamus Data & Bisnis | ✓ 30 evidence + kamus Web & Desain | ✓ 30 evidence + kamus Data Eng & AI | ✓ 30 evidence + kamus Infrastruktur | ✓ 30 evidence + kamus Rekayasa PL |
| Knowledge representation | ✓ 4 peran + R3 Skill inti | ✓ 5 peran + R1 Pewarisan domain | ✓ 4 peran + R5 Penetapan JobRole | ✓ 5 peran + R2 Teknologi implisit | ✓ 5 peran + R4 Skill pelengkap |
| Knowledge validation | ✓ kueri uji, verifikasi 54 baris, analisis 60 galat | ✓ kueri uji, verifikasi 57 baris, analisis 43 galat | ✓ kueri uji, verifikasi 57 baris, analisis 29 galat | ✓ kueri uji, verifikasi 57 baris, analisis 49 galat | ✓ kueri uji, verifikasi 56 baris, analisis 61 galat |
| Inferencing | ✓ semua aturan untuk peran irisan + R3 untuk semua peran | ✓ … + R1 untuk semua peran | ✓ … + R5 untuk semua peran | ✓ … + R2 untuk semua peran | ✓ … + R4 untuk semua peran |
| Explanation & justification | ✓ `rsbp explain` + gambar Neo4j | ✓ `rsbp explain` + gambar Neo4j | ✓ `rsbp explain` + gambar Neo4j | ✓ `rsbp explain` + gambar Neo4j | ✓ `rsbp explain` + gambar Neo4j |
| Laporan | ✓ subbab irisan, R3, validasi, 3.2–3.8 | ✓ subbab irisan, R1, validasi, skema 3.4 | ✓ subbab irisan, R5, validasi | ✓ subbab irisan, R2, validasi | ✓ subbab irisan, R4, validasi, hasil jaringan |
| Tanggung jawab lintas | ✓ koordinator evaluasi | ✓ gerbang `check-taxonomy` | ✓ pembekuan kamus + ekstraksi | ✓ impor Neo4j + kueri uji semua | ✓ analisis jaringan + kewajaran |

Kueri uji: 113/113 lolos di Neo4j. Verifikasi label dibagi rata (54–57 baris per orang). Analisis
galat mengikuti domain milik masing-masing, sehingga jumlahnya bergantung pada seberapa sering domain
itu muncul di sampel (29–61 galat); jenis pekerjaannya sama untuk setiap anggota. Keputusan
penempatan domain Andie (Database di bawah Data & AI, CMS di bawah Backend, Office Tool di bawah
Professional Skills) dipakai di kamus beku v2.

## Aturan bersama (tetap berlaku)

- Split evaluasi `data/annotation/split.csv` beku dan tidak dibuat ulang. Entri split test tidak dilihat saat menyetel kamus atau aturan.
- Label emas hanya dari manusia. Skor tidak boleh dikarang.
- Kamus tidak diubah lagi setelah dibekukan (Sab 12 Des 20.00).
- Telaah kewajaran hanya dari penilai berlatar TI. Bila belum ada jawaban sampai Senin pagi, tulis sebagai keterbatasan; jangan diisi sendiri.
- Hasil korpus primer (Mendeley) selalu dilaporkan berdampingan dengan gabungan.
- `.env` tidak dibagikan. Commit per fitur di cabang masing-masing, dan push hanya setelah sepakat.

Rincian per anggota: [Agil](tugas/1-agil.md) · [Andie](tugas/2-andie.md) · [Pradipta](tugas/3-pradipta.md) · [Hisyam](tugas/4-hisyam.md) · [Maulana](tugas/5-maulana.md)

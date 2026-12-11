# Pembagian Tugas FP-RSBP — v2 (per irisan pengetahuan)

Diperbarui 11 Desember 2026 (tenggat akhir Senin 14 Desember) menindaklanjuti masukan dosen (8 Des): *setiap anggota harus punya andil di setiap tahap, dari knowledge acquisition hingga visualization*. Pembagian v1 (satu orang satu proses) diarsipkan di `docs/arsip/`.

## Prinsip

1. **Irisan vertikal.** Ke-23 JobRole dibagi ke lima irisan. Setiap anggota mengerjakan irisannya di semua tahap: akuisisi pengetahuan, representasi, pembentukan rule, inferensi, visualisasi, evaluasi, dan laporan.
2. **Satu aturan per orang.** Empat aturan inferensi ditambah aturan penetapan JobRole menjadi lima aturan, masing-masing dipegang satu anggota dari definisi sampai kueri uji.
3. **Kepemilikan kamus per domain.** Setiap domain level 2 punya satu pemilik, jadi perubahan kamus tidak saling tabrak. Berkas kamus tetap satu dan digabung oleh Pradipta.
4. **Anotasi silang.** Setiap anggota melabeli 40 entri, dan setiap entri dilabeli dua anggota berbeda.
5. **Tanggung jawab lintas** (integrator) tetap ada supaya pipeline utuh, tetapi bukan satu-satunya tugas siapa pun.

## Irisan per anggota

| Anggota | Irisan | Peran (JobRole) | Entri | Domain milik (kamus) | Kamus tech/skill | Aturan milik |
| --- | --- | --- | ---: | --- | ---: | --- |
| 1. Agil | Data & Bisnis | Data Analyst, Business Analyst, Project Manager, Data Annotator | 1.967 | Data Analytics, Business Analysis, Project Management, Professional Skills (+ Office Tool) | 32 / 26 | R3 Skill inti |
| 2. Andie | Web & Desain | Backend Developer, Frontend Developer, Full Stack Developer, Web Developer, UI/UX Designer | 2.303 | Backend, Frontend, UI/UX Design | 74 / 9 | R1 Pewarisan domain |
| 3. Pradipta | Data Engineering & AI | Data Engineer, Data Scientist, AI/ML Engineer, Database Administrator | 2.445 | Data Engineering, Machine Learning & AI, Database | 61 / 19 | R5 Penetapan JobRole |
| 4. Hisyam | Infrastruktur & Keamanan | DevOps Engineer, Cloud Engineer, Security Engineer, Network & System Administrator, IT Support Specialist | 283 | DevOps, Cloud Computing, Networking & System Administration, Cybersecurity, IT Support | 61 / 14 | R2 Teknologi implisit |
| 5. Maulana | Rekayasa Perangkat Lunak & Enterprise | Software Engineer, Mobile Developer, QA Engineer, ERP Developer, IT Consultant | 1.732 | Programming Language, Mobile Development, Quality Assurance, Enterprise Systems, Software Development (skill umum) | 59 / 21 | R4 Skill pelengkap |

*Entri* = jumlah entri korpus yang ditetapkan ke peran irisan (graf integrasi 11 Des; 980 entri lainnya `Unknown`). Irisan Infrastruktur & Keamanan berentri paling sedikit, tetapi berisi lima peran yang datanya jarang. Di peran seperti itu, celah kamus dan ambang aturan paling sulit, dan irisan ini juga memegang Neo4j.

## Matriks andil per tahap

| Tahap | Agil | Andie | Pradipta | Hisyam | Maulana |
| --- | --- | --- | --- | --- | --- |
| **Akuisisi pengetahuan** | Evidence dan kamus domain Data Analytics, Business Analysis… | Evidence dan kamus domain Backend, Frontend… | Evidence dan kamus domain Data Engineering, Machine Learning & AI… | Evidence dan kamus domain DevOps, Cloud Computing… | Evidence dan kamus domain Programming Language, Mobile Development… |
| **Representasi** | Definisi 4 peran irisan + subpohon domain milik | Definisi 5 peran irisan + subpohon domain milik | Definisi 4 peran irisan + subpohon domain milik | Definisi 5 peran irisan + subpohon domain milik | Definisi 5 peran irisan + subpohon domain milik |
| **Pembentukan rule** | **R3 Skill inti** + kueri uji peran irisan | **R1 Pewarisan domain** + kueri uji peran irisan | **R5 Penetapan JobRole** + kueri uji peran irisan | **R2 Teknologi implisit** + kueri uji peran irisan | **R4 Skill pelengkap** + kueri uji peran irisan |
| **Inferensi & kueri** | 4 aturan untuk peran irisan di Neo4j | 4 aturan untuk peran irisan di Neo4j | 4 aturan untuk peran irisan di Neo4j | 4 aturan untuk peran irisan di Neo4j | 4 aturan untuk peran irisan di Neo4j |
| **Visualisasi & analisis** | Gambar Neo4j peran irisan + tafsir centrality/komunitas | Gambar Neo4j peran irisan + tafsir centrality/komunitas | Gambar Neo4j peran irisan + tafsir centrality/komunitas | Gambar Neo4j peran irisan + tafsir centrality/komunitas | Gambar Neo4j peran irisan + tafsir centrality/komunitas |
| **Evaluasi** | Anotasi silang 40 entri + analisis galat domain milik | Anotasi silang 40 entri + analisis galat domain milik | Anotasi silang 40 entri + analisis galat domain milik | Anotasi silang 40 entri + analisis galat domain milik | Anotasi silang 40 entri + analisis galat domain milik |
| **Laporan** | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik | Subbab irisan + subbab aturan milik |

## Tanggung jawab lintas (integrator)

| Anggota | Tanggung jawab |
| --- | --- |
| Agil | Koordinator evaluasi: split beku, anotasi silang (`scripts/anotasi_silang.py`), `eval-agreement`, adjudikasi, `eval-score`. |
| Andie | Penjaga taksonomi: `rsbp check-taxonomy` wajib hijau sebelum kamus dibekukan. |
| Pradipta | Penggabung dan pembeku kamus (`kamus-v2-final`) serta ekstraksi final. |
| Hisyam | Neo4j: impor final, cek keutuhan, menjalankan kueri uji semua anggota. |
| Maulana | Analisis jaringan final (`network --write-neo4j`), gambar, dan instrumen kewajaran. |

## Jadwal

| Tanggal | Tahap | Keluaran | Dari → ke |
| --- | --- | --- | --- |
| Jum 11 Des (malam) | Persiapan + mulai akuisisi | Gabungkan hasil folder FP, FP-Andie, dan FP-Maulana ke repo `FP-RSBP`; bagikan dokumen dan lembar anotasi; mulai tinjau evidence | Agil → semua |
| Sab 12 Des s.d. 12.00 | Akuisisi + representasi | Tinjauan evidence, usulan kamus domain milik, tinjauan definisi peran | Semua → Pradipta |
| Sab 12 Des siang–malam | Rule (draf) + anotasi silang | Definisi, parameter, dan Cypher aturan milik; mulai mengisi 40 entri anotasi; lembar kewajaran dikirim ke penilai | Semua |
| Sab 12 Des 20.00 | Pembekuan | `kamus-v2-final` + ekstraksi (Pradipta), `check-taxonomy` (Andie), impor Neo4j final (Hisyam) | Semua |
| Min 13 Des s.d. 12.00 | Rule final + anotasi selesai | Aturan milik dan kueri uji per peran; lembar anotasi 40 entri | Kueri → Hisyam; anotasi → Agil |
| Min 13 Des 13.00–21.00 | Inferensi, visualisasi, evaluasi | Kueri uji semua (Hisyam), jaringan final (Maulana), gambar per peran (semua), kesepakatan + adjudikasi daring + skor (Agil) | Semua |
| Min 13 Des 23.00 | Draf laporan | Subbab irisan dan aturan masuk ke dokumen laporan | Semua → Agil |
| Sen 14 Des pagi | Finalisasi + pengumpulan | Analisis galat, hasil kewajaran (bila penilai sudah menjawab), penyuntingan akhir, pengumpulan | Semua |

**Tenggat akhir: Senin 14 Desember 2026.** Pembentukan rule dimulai Sabtu sebagai draf. Definisi, parameter, dan Cypher tidak bergantung pada kamus beku. Hanya jawaban kueri uji yang menunggu kamus final (Sabtu 20.00).

## Anotasi silang

`scripts/anotasi_silang.py bagi` membagi 100 entri split ke 5 blok @20 entri (stratifikasi split × korpus, seed 42: setiap blok 12 dev + 8 test). Blok k dilabeli anggota k sebagai A dan anggota k+1 sebagai B:

| Blok | Anotator A | Anotator B |
| ---: | --- | --- |
| 1 | Agil | Andie |
| 2 | Andie | Pradipta |
| 3 | Pradipta | Hisyam |
| 4 | Hisyam | Maulana |
| 5 | Maulana | Agil |

Lembar per anggota ada di `data/annotation/anotasi_silang/anotasi_<Nama>.csv`. Setelah semua terisi, `python scripts\anotasi_silang.py gabung` membentuk ulang `anotasi_A.csv` dan `anotasi_B.csv` untuk alat evaluasi yang sudah ada. Skrip menolak bila ada entri yang hilang atau dilabeli orang yang salah.

**Keterbatasan yang harus dilaporkan.** Pada pembagian v2, semua anotator juga ikut menyusun aturan. Mitigasinya: anotasi dikerjakan tanpa melihat prediksi sistem, setiap entri punya dua anotator berbeda, perbedaan diselesaikan lewat adjudikasi, dan split test tidak pernah dipakai untuk menyetel aturan.

Bila lembar lama `anotasi_A.csv` (Andie) atau `anotasi_B.csv` (Maulana) sudah terlanjur diisi, pemiliknya boleh menyalin labelnya sendiri untuk entri di blok yang sekarang menjadi bagiannya.

## Aturan bersama (tetap berlaku)

- Split evaluasi `data/annotation/split.csv` beku dan tidak dibuat ulang. Entri split test tidak dilihat saat menyetel kamus atau aturan.
- Label emas hanya dari manusia. Skor tidak boleh dikarang.
- Kamus tidak diubah lagi setelah dibekukan (Sab 12 Des 20.00).
- Telaah kewajaran hanya dari penilai berlatar TI. Bila belum ada jawaban sampai Senin pagi, tulis sebagai keterbatasan; jangan diisi sendiri.
- Hasil korpus primer (Mendeley) selalu dilaporkan berdampingan dengan gabungan.
- `.env` tidak dibagikan. Commit per fitur di cabang masing-masing, dan push hanya setelah sepakat.

Rincian per anggota: [Agil](tugas/1-agil.md) · [Andie](tugas/2-andie.md) · [Pradipta](tugas/3-pradipta.md) · [Hisyam](tugas/4-hisyam.md) · [Maulana](tugas/5-maulana.md)

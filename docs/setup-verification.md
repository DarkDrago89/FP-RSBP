# Hasil pemeriksaan setup

Tanggal: 29 November 2026. Pemeriksaan dilakukan pada Windows, Python 3.10.11.

| Pemeriksaan | Hasil |
| --- | --- |
| Tes lokal `python -m unittest discover -s tests -v` | 7 tes lulus |
| Audit CSV utama melalui CLI | 776 kalimat unik, 259 kelompok posting hasil inferensi, 66 baris berflag |
| Pembanding pembacaan pandas | Sesuai hitungan audit CLI |
| Integritas unduhan | 8 file sesuai SHA-256 manifest; 3 PDF dapat dibaca, 2 ZIP lolos pemeriksaan integritas |
| Integritas resource | 7 file tabel cocok dengan profil hash; resource awal tidak berubah |
| Skill lokal | Ketiga SKILL.md lolos `quick_validate.py` |
| Analitik pada graf sintetis | Degree, closeness, betweenness, PageRank dan Louvain berhasil dijalankan; bukan hasil penelitian |
| Pembacaan workbook | Enam sheet codebook dapat dibaca dari environment proyek |
| Dependency | `pip check`: tidak ada requirement rusak |
| Docker Compose | Konfigurasi valid; startup dan port localhost sudah diuji; layanan kemudian dihentikan atas permintaan pengguna |
| Neo4j | 5.26.34 Community; `check-db` berhasil, termasuk sesudah container dibuat ulang |
| Schema | Diterapkan dua kali, tetap 4 constraint, 0 node penelitian |
| Git | `.env` dan `.venv` diabaikan; commit per fitur diizinkan setelah setup, tanpa push |

Image dikunci pada digest
`sha256:c5fd91e41d44858ea678813fd53f8e60602e771a7656c502385247ffbcb0aec0`.
Password acak dibuat lokal di `.env` tanpa ditampilkan pada output pemeriksaan.
Neo4j dihentikan setelah validasi atas permintaan pengguna; volume database tetap disimpan.
Jalankan `docker compose up -d` untuk menyalakannya kembali.
Snapshot dependency ada di `requirements.lock.txt`; versi dan pemeriksaan graf sintetis
tercatat di `docs/analysis/environment-check.json`.

Tes mencakup CSV dengan BOM, koma dan tanda baca teknologi, flag gabungan, ID ganda,
teks/field wajib kosong, jumlah field salah, berkas hilang, kebutuhan password,
probe database tanpa menulis data, dan penyembunyian detail galat koneksi.
Mock driver pada tes unit tidak menggantikan pemeriksaan koneksi nyata yang juga sudah dilakukan.

Kode SkillNER/HRGraph belum dieksekusi. Validasi ini belum mengukur kualitas ekstraksi,
inferensi, centrality hasil penelitian atau komunitas, karena fitur dan gold label tersebut
belum dibuat. Catatan metode dan rencana fitur ada di `docs/plans/2026-11-29-initial-design.md`.

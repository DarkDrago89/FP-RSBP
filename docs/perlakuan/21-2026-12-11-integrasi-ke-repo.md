# 21 — Penggabungan hasil ketiga folder ke repo FP-RSBP (11 Des 2026)

**Tujuan.** Langkah persiapan pembagian v2: semua anggota bekerja di satu repo, bukan di folder
paket masing-masing.

**Yang dilakukan.**
1. **Cadangan** repo sebelum diubah: `RSBP\FP-RSBP-cadangan-sebelum-integrasi-2026-12-11.zip`
   (128 berkas, tanpa `.env`, `.venv`, `.git`).
2. **Pemetaan perbedaan**: tidak ada konflik kode. Perubahan `src/` hanya dari FP (Agil); FP-Andie
   dan FP-Maulana tidak mengubah kode. `technology.csv` dari Agil, `skill.csv` dari Andie, dan
   salinan di FP-Maulana identik dengan keduanya.
3. **Disalin ke repo** (50 berkas): dari FP 40 (kode evaluasi dan praproses, tes, kamus Technology,
   skrip, dokumen, `docs/perlakuan/`, `reports/review/`); dari FP-Andie 5 (kamus Skill, skrip kamus
   dan skema, tinjauan, bab skema); dari FP-Maulana 5 (skrip visualisasi dan rekap kewajaran,
   kuesioner, lembar isian, bab hasil). Yang **tidak** disalin: `anotasi_A/B.csv` kosong (diganti
   anotasi silang), `serah-terima/`, `ISI-PAKET.md`/`TUGAS-*.md` versi paket, dan
   `reports/neo4j-kamus-agil/` (riwayat).
4. **Pipeline lengkap** dijalankan ulang dari repo (`scripts\run_pipeline.ps1` dengan Neo4j), lalu
   `gambar_skema.py` dan `visualisasi_neo4j.py`.

**Hasil verifikasi.**

| Cek | Hasil |
| --- | --- |
| Tes repo | **59 lulus** (49 lama + 7 evaluasi/praproses Agil + 2 anotasi silang + 1 urutan edges) |
| Entri dalam cakupan | 9.710 |
| `nodes.csv`, `evidence.csv`, ringkasan ekstraksi | Identik dengan graf integrasi (perlakuan 15) |
| `edges.csv` | Isi identik (12.878 relasi). Urutannya sempat berbeda, lihat temuan di bawah |
| Neo4j | Idempoten, anomali 0, kueri uji **32/32**, 0 beda dengan cermin Python |
| Jaringan | Sama dengan hasil Maulana; 346 node diberi skor, tanpa skor basi |

**Temuan dan perbaikan: `extract` tidak deterministik.** `edges.csv` memiliki urutan baris yang
berbeda setiap kali `rsbp extract` dijalankan, walaupun isinya sama (`nodes.csv` dan `evidence.csv`
stabil). Karena hash CSV dipakai sebagai `import_version`, data yang sama dianggap versi baru pada
setiap impor. Perbaikannya: `src/rsbp/extract.py` mengurutkan relasi dengan kunci
(type, start_label, start_name, end_label, end_name) sebelum menulis. Tesnya ada di
`tests/test_extract.py` (ditulis dulu dan gagal, lalu lulus). Sesudah perbaikan, dua kali `extract`
menghasilkan berkas yang sama persis, dan impor ulang data yang sama memberi versi yang sama
(`14035a0ed4a038f9`) tanpa relasi basi. Berkas ini wilayah R5 (Pradipta), jadi perubahannya perlu
diberitahukan kepadanya.

**Status git.** Belum ada commit. Hampir seluruh pipeline (`src/rsbp/*.py` selain `__main__`,
`scripts/`, `docs/`, `resource/dictionaries/`, `data/annotation/`) masih **untracked**, dan
`origin/main` masih berisi kerangka awal. Anggota lain baru bisa memakai repo ini setelah di-commit
dan di-push. Push dilakukan oleh pemilik repo sendiri; AGENTS.md melarang asisten melakukan push.
`data/processed/` dan `reports/` di-ignore, jadi setiap anggota membuatnya ulang dengan
`scripts\run_pipeline.ps1`.

**Folder lama.** `FP`, `FP-Andie`, dan `FP-Maulana` tidak diubah dan tetap menjadi arsip kerja.
Mulai sekarang, perubahan dilakukan di repo. Log perlakuan tetap ditulis di `FP/docs/perlakuan/`
(sesuai permintaan) dan disalin ke repo.

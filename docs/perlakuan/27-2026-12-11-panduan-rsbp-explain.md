# 27 — Panduan md `rsbp explain`, perbandingan dengan remote, dan perbaikan encoding (11 Des 2026)

**Permintaan.** "buatkan bentuk markdown untuk panduan ini juga" (versi md dari dokumen Word
`Contoh-Hasil-Explain-FP-RSBP.docx`), lalu "bandingkan ini dengan yang ada di FP-RSBP (git pull dulu)".

## 1. git fetch dan perbandingan

- `git fetch --all --prune`: `origin/main` tetap di `9c742ba`, jadi **tidak ada commit baru dari anggota lain**.
  Cabang `integrasi-pipeline-v2` unggul 16 commit (sekarang 18), belum di-push.
- Cabang vs `origin/main`: 107 berkas (100 baru, 7 diubah: `AGENTS.md`, `README.md`, `pyproject.toml`,
  `requirements.lock.txt`, `src/rsbp/__main__.py`, `.agents/skills/rsbp-data/SKILL.md`,
  `docs/analysis/dataset-review.md`), +14126/−24 baris. Tidak ada berkas yang dihapus.
- Folder `FP` vs repo `FP-RSBP` (tanpa `.git`, `.venv`, `.env`): 88 sama, 10 beda isi, 41 hanya di FP,
  104 hanya di repo. Repo adalah versi yang lebih baru untuk setiap berkas yang beda isi:
  `extract.py` (pengurutan `edges.csv`), `__main__.py` (perintah `explain`), `skill.csv` (80 → 89 skill
  dari Andie), dan `data/processed` hasil graf integrasi. Berkas yang hanya ada di FP adalah laporan Neo4j
  lama (`reports/neo4j-kamus-agil`, `reports/neo4j-integrasi`), zip serah-terima, dan `anotasi_A/B.csv`
  (kosong, 0 dari 100 terisi; digantikan oleh `data/annotation/anotasi_silang/`). **Tidak ada pekerjaan
  di FP yang hilang dari repo.**

## 2. Panduan md

`docs/panduan/penjelasan-rsbp-explain.md` (salinan di `FP/docs/panduan/`), ditautkan dari README:
fungsi lima aturan dan pemilik irisannya, persiapan (tanpa Neo4j), opsi perintah, cara membaca ✓/✗ dan
status eksplisit/kandidat, enam contoh nyata (satu per irisan anggota), hubungan dengan Neo4j, tabel
masalah umum (pesan galat asli untuk salah eja peran/entitas), dan daftar 23 nama peran.

Dibuat oleh skrip dari keluaran `Explainer` yang dijalankan saat itu; skrip berhenti bila keenam contoh
tidak identik dengan data dokumen Word (hasilnya identik).

## 3. Bug yang ditemukan: keluaran CLI gagal saat dialihkan

Saat menjalankan semua perintah dari panduan, `rsbp explain ... --teks` gagal dengan
`'charmap' codec can't encode character '\u2713'` setiap kali keluarannya dialihkan ke berkas/pipe:
Python di Windows memakai cp1252 untuk keluaran yang dialihkan. Keluaran JSON (`ensure_ascii=False`)
terkena hal yang sama untuk panah →. Konsol interaktif dan skrip `.ps1` (yang mengisi `PYTHONIOENCODING`)
tidak terdampak, jadi bug ini belum pernah terlihat.

- Tes dulu: `test_cli_text_output_survives_redirect_on_legacy_encoding` menjalankan CLI dengan
  `PYTHONIOENCODING=cp1252` dan gagal dengan pesan yang sama.
- Perbaikan: `_utf8_output()` di awal `main()` mengatur ulang stdout/stderr ke UTF-8.
- Sekalian: penjaga `if __name__ == "__main__"` di `tests/test_explain.py` dipindah ke akhir berkas;
  sebelumnya berada sebelum `ExplanationCypherTests`, sehingga kelas itu terlewat bila berkas dijalankan langsung.

## Verifikasi

- 66 tes lolos.
- Ke-13 perintah `rsbp` di panduan dijalankan dan semuanya berhasil, termasuk contoh `> hasil-git.md`.
  Berkas hasil pengalihan terbaca sebagai UTF-8.
- Semua tautan dalam panduan (14 anchor) mengarah ke judul atau contoh yang ada.
- Menjalankan ulang `rsbp preprocess` dan `rsbp extract` dari panduan menghasilkan `nodes.csv`, `edges.csv`,
  dan `evidence.csv` yang identik per byte. Hash-nya tetap `14035a0ed4a038f9`, sama dengan `import_version`
  di Neo4j.

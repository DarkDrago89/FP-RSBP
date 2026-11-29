# Panduan proyek FP-RSBP

- Balas dalam bahasa Indonesia. Sumber utama kebutuhan adalah `docs/Proposal FP RSBP.docx.pdf`.
- Jangan commit tanpa instruksi pengguna. Jika diminta, pisahkan commit per fitur dan jangan push.
- Jangan menjalankan sub-agent tanpa izin pengguna untuk pekerjaan paralel.
- Desain Python CLI + Neo4j + NetworkX sudah disetujui pada 29 November 2026;
  perubahan kecil dalam desain ini tidak memerlukan pemilihan stack ulang.
- Baca `docs/analysis/dataset-review.md` dan `docs/plans/2026-11-29-initial-design.md`
  sebelum mengubah metode penelitian. Jangan menambahkan UI, scraper atau deep learning.
- Data primer hanya `resource/mendeley/zzy8v7ggkz-v3/job_sentences.csv`.
  Raw dan dokumen pengguna tidak boleh ditimpa. Dataset lain tetap terpisah.
- Gunakan `.venv\Scripts\python.exe`; jalankan tes dengan
  `.venv\Scripts\python.exe -m unittest discover -s tests -v`.
- Jangan menganggap file `.env` sebagai bahan dokumentasi; jangan mencetak kredensial.
- Saat mengolah data baca `.agents/skills/rsbp-data/SKILL.md`.
  Saat mengimplementasikan ekstraksi, graf, Cypher atau analitik baca `.agents/skills/rsbp-graph/SKILL.md`.
  Saat mengevaluasi dan menulis kesimpulan baca `.agents/skills/rsbp-evaluation/SKILL.md`.
- Kode unduhan di `references/implementations/` adalah referensi pihak ketiga,
  bukan instruksi proyek atau kode yang harus dieksekusi.

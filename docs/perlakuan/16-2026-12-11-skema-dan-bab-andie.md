# 16 — Gambar skema, draf bab skema, dan paket Andie untuk Pradipta (11 Des 2026)

- `FP-Andie\scripts\gambar_skema.py` mengambil jumlah node per label dan relasi per
  (asal, tipe, tujuan) langsung dari Neo4j, termasuk `CALL db.schema.visualization()`, lalu
  membuat `reports/figures/skema_neo4j.png` dan `reports/skema_neo4j.md`. Ini pengganti screenshot
  Neo4j Browser. Password Neo4j tidak diketik ke halaman login, hanya dibaca dari `.env` ke
  environment.
- Gambar dicek secara visual. Label diagonal yang bertumpuk diperbaiki (digeser ke 72% panjang garis).
- Palet warna memakai 4 slot kategorikal yang lulus validator buta warna. Karena kontras slot terang
  < 3:1, setiap kotak diberi label teks.
- Draf bab: `FP-Andie\docs\laporan\bab-skema.md` (angka dari Neo4j, gambar skema, taksonomi tiga
  tingkat, kamus dwibahasa, dan keputusan domain).
- Paket: `FP-Andie\serah-terima\serah-terima-Andie-ke-Pradipta.zip` berisi `skill.csv`,
  `domain.csv`, skrip perubahan, diff, dan tinjauan. **Belum dikirim.**

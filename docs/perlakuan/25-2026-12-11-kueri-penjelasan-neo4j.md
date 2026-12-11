# 25 — Kueri penjelasan untuk Neo4j Browser: `cypher/50-penjelasan.cypher` (11 Des 2026)

**Tujuan.** Penjelasan *mengapa* sebuah kesimpulan muncul bisa diminta dan digambar langsung di
Neo4j Browser, sebagai bahan gambar aktivitas explanation & justification setiap anggota.

**Isi berkas** (format sama dengan `10-inferensi.cypher`; parameter `role`, `entity`,
`min_frequency`, `min_share`, `min_weight`, `limit`):

| Kueri | Aturan | Keluaran |
| --- | --- | --- |
| `jelaskan_pewarisan` | E1 / R1 | Semua rantai entitas → domain akar (Technology lewat ISA, Skill lewat PART_OF lalu ISA) |
| `jelaskan_teknologi_implisit` | E2 / R2 | Domain peran, jalur terpendek, bukti eksplisit, status eksplisit/kandidat/tidak disimpulkan, alasan |
| `jelaskan_skill_inti` | E3 / R3 | Frekuensi dan proporsi terhadap ambang, plus alasan negatif (frekuensi 0 tetap dijawab) |
| `jelaskan_pelengkap` | E4 / R4 | Skor, **peringkat** di antara semua calon, pemicu, status pelengkap / bukan / sudah kebutuhan kuat |
| `jelaskan_peran` | E5 / R5 | Entri, entri primer, domain peran dan rantainya |
| `graf_penjelasan_teknologi` | gambar | peran → domain ← ISA* ← teknologi (+ USES_TECH) |
| `graf_penjelasan_skill` | gambar | peran → REQUIRES_SKILL → skill → PART_OF → domain → ISA* |
| `graf_penjelasan_pelengkap` | gambar | kebutuhan kuat peran —CO_OCCURS_WITH→ entitas |

**Batasan yang ditulis di berkas.** Kalimat lowongan asli dan rincian metode penetapan peran tidak
ada di Neo4j, jadi untuk itu tetap memakai `rsbp explain`.

**Verifikasi.**
- `scripts/cek_kueri_penjelasan.py` (baru): untuk **23 peran** dan **292 pasangan peran–entitas**
  (dipilih otomatis: teknologi eksplisit, kandidat, dan tidak tersimpulkan; skill inti dan bukan
  inti; pelengkap dan bukan pelengkap), jawaban Neo4j dibandingkan dengan `rsbp explain`. Hasilnya
  **0 ketidakcocokan**, dan semua kueri graf bisa dijalankan.
- Peringatan Neo4j 5.26 (`CALL { WITH r }` usang) diperbaiki menjadi `CALL (r) { ... }`.
- Tes offline baru di `tests/test_explain.py` memeriksa kedelapan nama kueri, parameter yang
  dipakai, dan larangan sintaks subquery lama. Semua tes repo lulus.

**Dokumen tugas.** Butir gambar Neo4j pada aktivitas Explanation & justification (`docs/tugas/1–5`,
pembagian v2 md (4 salinan) dan Word) sekarang merujuk ke kueri `graf_penjelasan_*`. README
diperbarui.

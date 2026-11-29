# Skillset implementasi proyek

Tiga skill lokal berikut dibuat untuk digunakan lintas sesi di repo ini.
`AGENTS.md` mengarahkan pembacaan skill sesuai tahap, tanpa memasang skill global baru.

| Tahap | Skill lokal | Hasil yang dijaga |
| --- | --- | --- |
| Audit dan preprocessing | [rsbp-data](../.agents/skills/rsbp-data/SKILL.md) | Unit kalimat, flag, raw, provenance dan pemisahan sumber |
| Ekstraksi, Neo4j dan NetworkX | [rsbp-graph](../.agents/skills/rsbp-graph/SKILL.md) | Alias, skema, evidence, import idempotent dan bobot yang benar |
| Evaluasi dan laporan | [rsbp-evaluation](../.agents/skills/rsbp-evaluation/SKILL.md) | Holdout, label manual, metrik dan batas kesimpulan |

Contoh permintaan lanjutan:

- "Gunakan rsbp-data untuk menyiapkan tabel evidence tanpa mengubah raw."
- "Gunakan rsbp-graph untuk mengimplementasikan kamus alias dan pencocokan teknologi."
- "Gunakan rsbp-evaluation untuk membuat paket anotasi manual dan aturan penilaian."

Skill yang sudah tersedia di lingkungan dapat ditambahkan saat dibutuhkan:
Ponytail/lean-build untuk fitur kecil, surgical-patch untuk bug, safe-refactor untuk
restrukturisasi, PDF/Spreadsheets untuk sumber, scientific-critical-thinking untuk
meninjau klaim, dan scientific-visualization untuk gambar hasil penelitian.
Tidak semuanya perlu dimuat pada setiap tugas. Proyek tidak memerlukan skill deep learning
atau agent paralel untuk setup ini. Aturan commit dan izin paralel ada di `AGENTS.md`.

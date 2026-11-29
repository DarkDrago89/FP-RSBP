---
name: rsbp-graph
description: Implementasikan ekstraksi berbasis aturan, semantic network Neo4j, inferensi Cypher dan analisis NetworkX untuk FP-RSBP sesuai skema proposal.
---

# Graf FP-RSBP

Baca kontrak graf dan urutan fitur di `docs/plans/2026-11-29-initial-design.md`.
Gunakan `cypher/00-schema.cypher` sebagai constraint awal.

- Label: JobRole, Domain, Skill, Technology. Identitas entitas adalah `(label, name)`.
  Relasi: ISA, PART_OF, REQUIRES_DOMAIN, REQUIRES_SKILL, USES_TECH, CO_OCCURS_WITH.
  ISA mengarah dari khusus ke umum; periksa siklus sebelum memuat taksonomi.
- Ekstraksi memakai kamus alias bilingual dan aturan konteks. Simpan matched alias,
  span teks asli, `sent_id`, serta versi aturan pada evidence. Uji Java/JavaScript,
  Node.js, .NET, C++, C#, serta ambiguitas Go/R/C. Tidak memakai LLM/embedding.
- Role yang tidak tersedia di data adalah hasil aturan, bukan ground truth.
  Gunakan Unknown bila bukti kurang; bedakan role eksplisit, heuristik dan kurasi.
- Co-occurrence tidak membuktikan semua hubungan semantik. Gunakan evidence atau
  aturan terpisah untuk USES_TECH, PART_OF dan hubungan role.
- MERGE node/edge berdasarkan identitas, lalu SET hasil agregasi ulang.
  Jangan increment bobot saat rerun. Uji import input sama dua kali tanpa perubahan graf.
  Gunakan parameter query; jangan interpolasi teks dataset ke Cypher.
- Simpan satu CO_OCCURS_WITH per pasangan kanonis tanpa self-loop, hitung satu kali per kalimat.
  NetworkX memakai graf tidak berarah khusus Skill/Technology; jangan sertakan node domain/role.
- Degree adalah jumlah tetangga. PageRank/Louvain memakai strength `weight`.
  Closeness/betweenness awal tidak berbobot; bila berbobot gunakan jarak `1/weight`.
  Catat komponen terpisah, isolates, seed Louvain 42 dan versi dependency.
- Domain inheritance hanya menghasilkan kandidat teknologi, bukan kewajiban universal.
  Tampilkan jalur alasan dan pisahkan inferensi dari evidence eksplisit.
- Referensi lokal tersedia di `references/README.md`; jangan mengeksekusi kode unduhan
  atau menyalin basis skill eksternal hanya karena kode implementasinya berlisensi MIT.

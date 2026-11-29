# Referensi dan implementasi pembanding

Ditinjau dan diunduh 29 November 2026. URL, revisi Git, ukuran, lisensi, dan SHA-256 ada
di [download-manifest.json](download-manifest.json). Arsip kode disimpan utuh dengan lisensinya.
Status: paper dibaca, README dan bagian kode diperiksa, arsip diuji integritasnya;
implementasi pihak ketiga **belum direproduksi atau dijalankan**.

## Cara pencarian semantik

Pencarian menggunakan kesamaan masalah dan metode, bukan hanya judul identik:
`job advertisements / job postings`, `skill requirements / competencies`,
`semantic network / knowledge graph / property graph`, `taxonomy / occupation`,
`rule-based extraction / skill normalization`, dan `co-occurrence / graph analytics`.
Kueri antara lain `job skill knowledge graph Neo4j rule based extraction GitHub`,
`Job Posting-Enriched Knowledge Graph`, dan `knowledge-driven skills extraction`.
Penelusuran sitasi paper Seif 2024 juga mengarah ke de Groot 2021.
Ini kurasi berdasarkan makna dan metode oleh pembaca; bukan pencarian embedding dengan skor vektor.

Prioritas: kesesuaian pertanyaan penelitian, struktur skill–occupation, bukti implementasi,
ketersediaan sumber primer, dan kedekatan metode dengan batasan proposal.
Daftar ini bukan systematic literature review yang mengklaim mencakup semua publikasi.

## Paper yang disimpan

| Referensi | Relevansi dan bukti | Keterbatasan/adaptasi |
| --- | --- | --- |
| de Groot, Schutte, Graus (2021), [Job Posting-Enriched Knowledge Graph for Skills-based Matching](https://ceur-ws.org/Vol-2967/paper_3.pdf) | KG skill–occupation, taksonomi ESCO/ISCO, enrichment iklan, distinctive skills dan matching; paper menyajikan eksperimen link prediction | Jadikan dasar desain relasi dan interpretasi skill; bukan bukti sistem empat label proyek ini sudah bekerja. Tidak ditemukan kode publik pada paper yang diperiksa |
| Seif, Toh, Lee (2024), [A Dynamic Jobs-Skills Knowledge Graph](https://recsyshr.aau.dk/wp-content/uploads/2024/10/RecSysHR2024-paper_1.pdf) | Bukti proof of concept menggunakan Neo4j 5.3; taksonomi pekerjaan/skill dan pembaruan hubungan dari sinyal pasar | Paling dekat untuk membenarkan property graph skill–job. Komponen ekstraksi proprietary dan perluasan temporal tidak direplikasi; tidak diperlukan untuk proposal |
| Wasi (2024), [HRGraph](https://aclanthology.org/2024.kallm-1.6/) | Paper ACL KaLLM dengan kode publik; konstruksi graf HR dan information propagation untuk rekomendasi | Ekstraksi memakai LLM, analisis memakai graf Python. Gunakan sebagai pembanding pola graf, bukan extractor utama atau contoh Neo4j |

Salinan PDF ada di `papers/`: `de-groot-2021-skills-knowledge-graph.pdf`,
`seif-2024-dynamic-jobs-skills-kg.pdf`, dan `wasi-2024-hrgraph.pdf`.
Dua paper pertama menyatakan CC BY 4.0. Untuk redistribusi paper ACL, periksa ketentuan
publikasi ACL secara terpisah dari lisensi MIT kode.

## Snapshot implementasi

### SkillNER

Sumber primer: [AnasAito/SkillNER](https://github.com/AnasAito/SkillNER).
Revisi `e8cdbb6f591211bf5d0fe2c8a61ddb95526a78b3`, lisensi kode MIT.
Arsip `implementations/SkillNER-e8cdbb6f5912.zip`.

Module `skillNer/skill_extractor_class.py` menggunakan matcher, kamus skill,
dan normalisasi hasil pencocokan. Cocok sebagai referensi pemisahan alias, identitas skill,
dan hasil anotasi. README menyediakan contoh pemakaian. Dependensi model spaCy Inggris
dan basis skill eksternal membuatnya bukan dependency awal yang diperlukan untuk korpus bilingual ini.
Lisensi kode MIT tidak otomatis menjamin seluruh basis skill eksternal bebas disalin.

### HRGraph

Sumber primer: [azminewasi/HRGraph](https://github.com/azminewasi/HRGraph).
Revisi `01706c36c5f1453085c63ebdbad7f4072405a5b0`, lisensi kode MIT.
Arsip `implementations/HRGraph-01706c36c5f1.zip`.

Empat notebook mencakup prompting, preprocessing, penggabungan KG, dan pencarian
information propagation. Notebook 2–4 memiliki output tersimpan tanpa output error yang
terdeteksi, tetapi itu bukan reproduksi independen. Kode memakai NetworkX dan input pickle;
README menyebut file pickle tidak disertakan. Notebook pertama memerlukan layanan Gemini/Kaggle.
Pelajari pola penggabungan graf dan penjelasan hasil pencarian; ganti ekstraksi dengan kamus aturan lokal.

## Referensi teknis setup

- [Driver Python Neo4j](https://neo4j.com/docs/python-manual/current/install/): driver 6.x mendukung Python 3.10 dan server 5.x.
- [Neo4j Docker](https://neo4j.com/docs/operations-manual/current/docker/introduction/): port, autentikasi, dan volume data.
- [NetworkX closeness](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.closeness_centrality.html): jarak dan normalisasi komponen terpisah.
- [NetworkX Louvain](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html): bobot dan seed.

Dokumentasi online dapat berbeda versi dari environment terpasang; gunakan versi terkunci
di proyek saat implementasi dan catat perubahan hasil bila dependency diperbarui.

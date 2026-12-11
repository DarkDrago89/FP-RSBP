# 26 — Panduan md kueri penjelasan dan cara memasukkannya ke Neo4j (11 Des 2026)

**Berkas.** `docs/panduan/kueri-penjelasan-neo4j.md` (repo `FP-RSBP`, salinannya di `FP/docs/panduan/`),
dengan tautan dari `README.md`.

**Isi.**
1. Memasukkan data ke Neo4j: menyalakan Docker, `.env`, `docker compose up -d`, memuat password ke
   environment tanpa mencetaknya, lalu `scripts\run_pipeline.ps1` (atau per langkah: preprocess,
   extract, `import --twice`, integrity, infer, `network --write-neo4j`), dan kueri cek isi database.
2. Membuka Neo4j Browser (`http://localhost:7474`, `neo4j://localhost:7687`).
3. Memasukkan kueri: `:params {...}` sekaligus, menempel blok kueri, menyimpan sebagai favorit,
   mengekspor gambar PNG/SVG, dan memakai nama baku.
4. Tabel ambang skill inti (`min_frequency`, `min_share`, entri) untuk ke-23 peran.
5. Lima kueri `jelaskan_*`, masing-masing dengan cara membaca dan **contoh hasil nyata** dari
   database (Backend Developer + Laravel, Cloud Engineer + Git kandidat, QA Engineer + Pengujian
   Perangkat Lunak, Data Analyst + Debugging negatif, Data Analyst + JavaScript pelengkap peringkat 2).
6. Tiga kueri gambar `graf_*`.
7. Cara memastikan kesesuaian dengan `scripts/cek_kueri_penjelasan.py`.
8. Batasan (kalimat asli dan metode penetapan peran tidak ada di Neo4j; hasil penjelasan tidak disimpan).
9. Tabel masalah umum.

**Cara dibuat.** Kueri disalin otomatis dari `cypher/50-penjelasan.cypher`, sehingga pasti sama dengan
yang diuji. Contoh hasil dan ambang diambil langsung dari Neo4j dan basis pengetahuan.

**Verifikasi.** Seluruh 9 blok Cypher dan 9 baris `:params` **dibaca dari berkas md** lalu dijalankan ke
Neo4j. Semuanya berjalan, dan kueri cek isi database memberi Domain 55, JobRole 23, Skill 89,
Technology 287. Antarmuka Neo4j Browser sendiri tidak dioperasikan secara otomatis, karena login
memerlukan password dari `.env`.

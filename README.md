# FP-RSBP

Pemodelan semantic network kebutuhan skill dari iklan lowongan kerja IT Indonesia
menggunakan Neo4j. Desain awal memakai **Python CLI + Neo4j + NetworkX**.

- [Analisis proposal dan dataset](docs/analysis/dataset-review.md)
- [Desain, kontrak graf, dan urutan fitur](docs/plans/2026-11-29-initial-design.md)
- [Referensi paper dan implementasi yang diunduh](references/README.md)
- [Skillset proyek](docs/skillset.md)
- [Hasil pemeriksaan setup](docs/setup-verification.md)

## Menjalankan Python

Gunakan Python 3.10 atau lebih baru. Versi yang telah diperiksa pada komputer ini adalah
Python 3.10.11. Jalankan perintah PowerShell berikut dari root repo:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m rsbp audit
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Jika `.venv` sudah tersedia dari setup awal, langsung jalankan audit dan tes.
Audit memeriksa CSV utama dan menampilkan JSON ke terminal tanpa mengubahnya.
Untuk file lain dengan skema yang sama gunakan `audit --data path\ke\job_sentences.csv`.
Snapshot environment lengkap ada di `requirements.lock.txt`; untuk mereproduksinya:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
```

Snapshot dibuat untuk Python 3.10 pada Windows. Uji ulang kompatibilitas saat pindah versi
Python/platform. Dependency utama dipatok di `pyproject.toml`.

## Menyiapkan Neo4j lokal

Docker Desktop harus berjalan dengan Linux containers. Compose menggunakan Neo4j Community
5.26.34, tanpa plugin GDS pada setup awal. NetworkX disediakan untuk analisis berikutnya,
dengan SciPy untuk PageRank. Image Docker dikunci dengan digest pada `compose.yaml`.
Perbarui versi/digest secara sengaja dan uji ulang saat memperbarui environment.

Buat password acak lokal sekali. Perintah ini menolak menimpa `.env` yang sudah ada:

```powershell
.\.venv\Scripts\python.exe -c "import secrets; from pathlib import Path; p=Path('.env'); p.open('x', encoding='utf-8').write('NEO4J_PASSWORD=' + secrets.token_urlsafe(24) + '\n')"
docker compose up -d
```

Alternatif: salin `.env.example` ke `.env` dan isi password. `.env` diabaikan Git.
Browser tersedia di `http://localhost:7474`, Bolt di `bolt://localhost:7687`.
Port hanya dibuka pada localhost. Login user `neo4j` dengan password lokal tersebut.

Tunggu sampai Neo4j siap (lihat `docker compose logs --tail 20`) sebelum memeriksa koneksi.
Compose membaca `.env` otomatis. Python membaca environment shell; muat password untuk
pemeriksaan koneksi tanpa mencetak nilainya:

```powershell
$env:NEO4J_PASSWORD = (Get-Content -LiteralPath .env | Where-Object { $_.StartsWith('NEO4J_PASSWORD=') }).Substring(15)
.\.venv\Scripts\python.exe -m rsbp check-db
```

Opsional untuk instance yang sudah ada: isi `NEO4J_URI`, `NEO4J_USER`, `NEO4J_DATABASE`
dan `NEO4J_PASSWORD`. `check-db` hanya memverifikasi koneksi dan menjalankan `RETURN 1`.

Jalankan statement di `cypher/00-schema.cypher` melalui Neo4j Browser untuk memasang empat
constraint. Jalankan `cypher/01-inspect.cypher` untuk memeriksa constraint dan jumlah node/edge.
Database baru masih kosong; setup tidak memasukkan fakta penelitian atau data demonstrasi.
`docker compose down` menghentikan layanan sambil mempertahankan volume.
Jangan menghapus volume ketika ingin mempertahankan hasil import. Mengubah password di `.env`
tidak mengganti password database yang sudah tersimpan di volume.

## Data dan cakupan

Data primer: [Mendeley v3, DOI 10.17632/zzy8v7ggkz.3](https://data.mendeley.com/datasets/zzy8v7ggkz/3),
Tri Handayani, CC BY 4.0. Raw lokal di `resource/mendeley/zzy8v7ggkz-v3/`.
Salinan mentah tidak diubah. Metadata dan manifest merekam atribusi dan checksum.
File utama berisi 776 kalimat dengan ID posting hasil inferensi, tanpa judul pekerjaan asli.

Workbook dan dua CSV lain milik pengguna dipertahankan sebagai resource terpisah;
tidak digabung ke korpus utama karena batasan proposal. Simpan output turunan ke
`data/processed/` dan laporan eksekusi ke `reports/` (keduanya diabaikan Git).

Setup menyediakan audit, pemeriksaan koneksi, schema awal, tes, analisis sumber dan skill.
Kamus entitas, extractor, import, empat aturan inferensi, perhitungan centrality/Louvain,
dan gold label evaluasi adalah fitur penelitian berikutnya. Rincian ada pada desain.
Commit dilakukan per fitur hanya saat diminta pengguna. Push dilakukan pengguna.

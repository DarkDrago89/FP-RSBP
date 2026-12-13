# FP-RSBP

Pemodelan semantic network kebutuhan skill dari iklan lowongan kerja IT Indonesia
menggunakan Neo4j. Desain awal memakai **Python CLI + Neo4j + NetworkX**.

- [Analisis proposal dan dataset](docs/analysis/dataset-review.md)
- [Desain, kontrak graf, dan urutan fitur](docs/plans/2026-11-29-initial-design.md)
- [Referensi paper dan implementasi yang diunduh](references/README.md)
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
Tri Handayani, CC BY 4.0. Raw lokal di `resource/mendeley/zzy8v7ggkz-v3/` (776 kalimat).
Sejak 7 Desember 2026 korpus tambahan dari portal ikut diproses: Glints (3 berkas),
Jobstreet (2 berkas) dan workbook Web Developer. Raw tidak diubah; keputusan unit,
deduplikasi dan cakupan dicatat di [dataset-review](docs/analysis/dataset-review.md#perubahan-cakupan-7-desember-2026).
Hasil selalu dilaporkan juga untuk korpus primer saja.

## Menjalankan pipeline

```powershell
powershell -ExecutionPolicy Bypass -File scripts\run_pipeline.ps1            # dengan Neo4j
powershell -ExecutionPolicy Bypass -File scripts\run_pipeline.ps1 -Offline   # tanpa Docker
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

| Tahap | Perintah | Keluaran |
| --- | --- | --- |
| Pra-pemrosesan | `rsbp preprocess` | `data/processed/entries.csv`, `postings.csv` |
| Split evaluasi (sekali) | `rsbp eval-split` | `data/annotation/split.csv`, template anotasi |
| Validasi taksonomi | `rsbp check-taxonomy` | ringkasan kamus; gagal bila ada siklus/alias bentrok |
| Ekstraksi | `rsbp extract` | `evidence.csv`, `entry_predictions.csv`, `nodes.csv`, `edges.csv` |
| Neo4j | `rsbp import --twice`, `rsbp integrity` | `reports/neo4j/` |
| Inferensi | `rsbp infer` (`--offline` tanpa Neo4j) | `reports/inference/`, kueri uji |
| Analisis jaringan | `rsbp network [--write-neo4j]` | `reports/network/`, `reports/figures/` |
| Penjelasan (explanation & justification) | `rsbp explain --role "<peran>" [--entity <nama>] [--teks]` | `reports/explanation/*.md`: jalur penalaran 5 aturan + kalimat lowongan asli. Versi Neo4j Browser: `cypher/50-penjelasan.cypher` (`jelaskan_*` tabel, `graf_*` gambar), dicek dengan `scripts/cek_kueri_penjelasan.py` |
| Hasil per irisan (pembagian v2) | `scripts/kerja_irisan.py`, `scripts/tulis_bab_irisan.py` (butuh Neo4j) | `docs/laporan/irisan/<n>-<anggota>.md` (semua aturan, kesimpulan janggal, penjelasan, gambar jalur, sentralitas) dan draf `docs/laporan/bab-irisan-<anggota>.md` |
| Perubahan kamus v2 | `scripts/perubahan_kamus_irisan.py` (idempoten) | kamus beku; dasar keputusan di `docs/review/tinjauan-evidence-irisan.md` |
| Evaluasi | lihat [Menjalankan evaluasi](#menjalankan-evaluasi) | `data/annotation/anotasi_final.csv`, `reports/evaluation/` (skor, galat, tabel bab) |
| Kewajaran (proposal 3.8) | `scripts/buat_lembar_kewajaran.py` (dari `reports/network/`), lalu `scripts/rekap_kewajaran.py <lembar penilai>` | `data/annotation/kewajaran_isian.csv` (14 butir, kolom penilaian kosong); rekap butuh lembar yang sudah diisi penilai TI |

## Menjalankan evaluasi

Label emas berasal dari anotasi tim (`data/annotation/anotasi_bahasa_natural.csv`) yang dipetakan
ke nama baku kamus lewat `data/annotation/pemetaan_label.csv`. Lembar verifikasi per anggota dikirim
sebagai Excel (`data/annotation/excel/`). Urutan dari lembar yang sudah kembali sampai tabel bab:

```powershell
# 1. Salin isian Excel yang kembali (taruh di data\annotation\excel\ dengan nama yang sama) ke CSV kerja
.\.venv\Scripts\python.exe scripts\lembar_excel.py dari-excel
# 2. Tulis hasil cek anggota ke lembar pemetaan (ditolak bila ada cek kosong atau nama bukan nama baku)
.\.venv\Scripts\python.exe scripts\pemetaan_anotasi.py gabung-verifikasi
# 3. Bentuk label emas data\annotation\anotasi_final.csv dan validasi
.\.venv\Scripts\python.exe scripts\pemetaan_anotasi.py terapkan
# 4. Kesepakatan antar-anotator pada 20 entri sampel
.\.venv\Scripts\python.exe -m rsbp eval-agreement --a data\annotation\anotasi_final.csv --b data\annotation\anotasi_kedua.csv
# 5. Skor P/R/F1 per split dan per korpus (gabungan + primer saja), galat, dan tabel bab
powershell -ExecutionPolicy Bypass -File scripts\minggu2.ps1 -Final
```

Langkah 5 butuh `data/processed/entry_predictions.csv` dari tahap ekstraksi. Hasilnya:
`reports/evaluation/scores.json`, `errors.csv` (bahan analisis galat), `agreement.json`,
`disagreements.csv`, dan `tabel_bab.md`. Lembar baru dibuat dengan `pemetaan_anotasi.py
bagi-verifikasi`, `pemetaan_anotasi.py sampel-kedua`, dan `lembar_excel.py ke-excel`; ketiganya
tidak menimpa lembar yang sudah ada tanpa `--force`.

## Merakit laporan

Draf bab ada di `docs/laporan/` (satu berkas per bab dan per anggota). Gabungkan menjadi satu berkas
untuk penyuntingan akhir dengan:

```powershell
.\.venv\Scripts\python.exe scripts\rakit_laporan.py
```

Hasilnya `docs/laporan/laporan-lengkap.md`. Sunting draf babnya, lalu rakit ulang.

Kamus kurasi ada di `resource/dictionaries/` (domain, technology, skill, jobrole).
Kueri inferensi bernama ada di `cypher/10-inferensi.cypher` dan dapat ditempel ke Neo4j Browser.
`data/processed/` dan `reports/` dapat dibuat ulang dan diabaikan Git; `data/annotation/` tidak.

## Pembagian tugas

Pembagian lima anggota, kepemilikan berkas, dan jadwal dua minggu (7–13 dan 14–20 Desember 2026)
ada di [docs/pembagian-tugas.md](docs/pembagian-tugas.md). Paket zip per anggota dibuat dengan
`.\.venv\Scripts\python.exe scripts\build_member_zips.py` ke `dist/pembagian/`.
Commit dilakukan per fitur hanya saat diminta pengguna. Push dilakukan pengguna.

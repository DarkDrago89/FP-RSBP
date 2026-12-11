# Tugas 4 — Hisyam: Implementasi Neo4j (Import + Inferensi)

## ✅ Fokus MINGGU INI (Sen 7 – Min 13 Des 2026) — wajib selesai

- [ ] Nyalakan Neo4j (lihat "Menjalankan"), jalankan `rsbp import --twice`, `rsbp integrity`,
      `rsbp infer`. Pastikan `idempotent: true`, anomali 0, kueri uji 32/32.
- [ ] **Putuskan ambang skill inti**: baca `reports/inference/distribusi_frekuensi.json`, lalu
      tetapkan aturan di `core_skill_threshold()` (`src/rsbp/inference.py`, bagian bertanda
      `TODO(human)`). Proposal mensyaratkan ambang dipilih **setelah** melihat distribusi.
- [ ] Tinjau `data/annotation/kueri_uji_inferensi.csv`: setujui jawaban yang diharapkan, tambah
      minimal 5 kueri uji (termasuk kasus negatif).
- [ ] Sabtu 12 Des: import ulang dengan kamus final dari Pradipta.

## 📅 Minggu 2 (14 – 20 Des)

- [ ] Perbaiki aturan **skill pelengkap** (lihat keterbatasan di bawah), jalankan ulang kueri uji.
- [ ] Ambil screenshot Neo4j Browser untuk aturan inferensi (bersama Maulana).
- [ ] Tulis bab implementasi Neo4j + inferensi (draf di bawah).

## Tanggung jawab

| Bagian | Keluaran |
| --- | --- |
| Constraint | 4 constraint keunikan `name` per label (`cypher/00-schema.cypher`) |
| Import | `MERGE` pada `(label, name)` + `SET` agregasi; dijalankan ulang tidak menggandakan |
| Inferensi | 4 aturan Cypher: pewarisan domain, teknologi implisit, skill inti, skill pelengkap |
| Tambahan | Cek keutuhan graf; kueri uji ketepatan inferensi |

## Berkas milik

- `src/rsbp/graphdb.py` — import idempoten, pemeriksaan keutuhan (CSV dan Neo4j)
- `src/rsbp/inference.py` — pembaca kueri bernama, cermin Python `OfflineGraph`, kueri uji
- `cypher/00-schema.cypher`, `01-inspect.cypher`, `10-inferensi.cypher`, `20-integritas.cypher`
- `compose.yaml`, `.env.example`
- `data/annotation/kueri_uji_inferensi.csv` (32 kueri uji dengan jawaban manual)
- `tests/test_graphdb_inference.py`, `tests/test_cli.py`

## Menjalankan

```powershell
# sekali saja: buat password lokal acak (tidak menimpa .env yang sudah ada)
.\.venv\Scripts\python.exe -c "import secrets; from pathlib import Path; p=Path('.env'); p.open('x', encoding='utf-8').write('NEO4J_PASSWORD=' + secrets.token_urlsafe(24) + '\n')"
docker compose up -d
$env:NEO4J_PASSWORD = (Get-Content -LiteralPath .env | Where-Object { $_.StartsWith('NEO4J_PASSWORD=') }).Substring(15)
.\.venv\Scripts\python.exe -m rsbp import --twice
.\.venv\Scripts\python.exe -m rsbp integrity
.\.venv\Scripts\python.exe -m rsbp infer
# tanpa Docker: .\.venv\Scripts\python.exe -m rsbp infer --offline
```

Neo4j Browser: `http://localhost:7474` (user `neo4j`). Kueri bisa ditempel dari
`cypher/10-inferensi.cypher` setelah mengisi `:param`.

## Hasil saat ini (Neo4j 5.26 Community, terukur 7 Des 2026)

| Pemeriksaan | Hasil |
| --- | --- |
| Node | Domain 55, JobRole 23, Skill 80, Technology 235 (393) |
| Relasi | ISA 292, PART_OF 80, REQUIRES_DOMAIN 46, REQUIRES_SKILL 901, USES_TECH 1.275, CO_OCCURS_WITH 8.481 |
| Import dua kali | Jumlah node/relasi, Σ`weight` (43.358) dan Σ`frequency` identik → **idempoten** |
| Relasi versi lama | Dibersihkan otomatis berdasarkan `import_version` (hash CSV), bukan hapus database |
| Keutuhan (9 cek) | Node ganda 0, multi-label 0, tanpa nama 0, tanpa relasi 0, siklus ISA 0, self-loop 0, dua arah 0, teknologi tanpa domain akar 0, relasi di luar skema 0 |
| Kueri uji inferensi | **32/32 benar** (termasuk 6 kasus negatif) |
| Neo4j vs cermin Python | 0 perbedaan pada 6 kueri × 23 peran/6 teknologi |

Contoh hasil aturan:
- *Teknologi implisit* Backend Developer: 73 teknologi via `ISA*`; 55 eksplisit (mis. Java 128,
  PHP 79, Laravel 61), 18 berstatus **kandidat** (hanya dari taksonomi).
- *Skill inti* Data Analyst (ambang default ≥21 & ≥5%): Analisis Data (475; 26,1%), Statistika,
  Komunikasi, Pelaporan Data, Visualisasi Data, Kerja Sama Tim.
- *Skill inti* QA Engineer: Pengujian Perangkat Lunak (41,5%), Penyusunan Test Case (28,3%), …

## Draf bab laporan: Implementasi Neo4j dan Inferensi

CSV node/relasi dimuat melalui driver Python dengan kueri `UNWIND $rows … MERGE … SET`. Label dan
tipe relasi diambil dari whitelist skema, sementara seluruh nilai data dikirim sebagai parameter,
sehingga teks dataset tidak pernah diinterpolasi ke Cypher. Bobot dihitung ulang dari evidence lalu
di-`SET`, bukan ditambah, sehingga import berulang menghasilkan graf identik.

Empat aturan inferensi (`cypher/10-inferensi.cypher`) dihitung saat kueri dan tidak disimpan
sebagai relasi baru, agar kandidat hasil penalaran terpisah dari bukti eksplisit:

1. **Pewarisan domain** — `(t:Technology)-[:ISA*1..]->(d:Domain)`; jalur penalaran ikut ditampilkan.
2. **Teknologi implisit** — peran `REQUIRES_DOMAIN` d dan teknologi `ISA*` d; hasil diberi status
   `eksplisit` (pernah disebut bersama peran) atau `kandidat` (hanya dari taksonomi). Kandidat tidak
   berarti setiap iklan peran itu meminta teknologi tersebut.
3. **Skill inti** — `REQUIRES_SKILL.frequency ≥ ambang absolut` dan proporsi terhadap jumlah entri
   peran `≥ ambang relatif`.
4. **Skill pelengkap** — entitas dengan `CO_OCCURS_WITH.weight` tinggi terhadap kebutuhan kuat
   peran, tetapi belum menjadi kebutuhan kuat peran itu sendiri.

**Keterbatasan yang harus dilaporkan.** Aturan 4 dengan bobot mentah cenderung merekomendasikan
*hub* (skill generik yang muncul bersama hampir semua entitas), mis. Backend Developer →
"Analisis Data". Usulan perbaikan Minggu 2: normalisasi bobot (mis. lift/PMI atau
`weight / sqrt(freq_x * freq_y)`), atau tidak memakai skill Professional Skills sebagai pemicu.

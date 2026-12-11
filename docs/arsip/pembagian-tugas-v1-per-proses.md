# Pembagian tugas FP-RSBP (jadwal 2 minggu)

Status 7 Desember 2026: seluruh pipeline sudah diimplementasikan dan berjalan end-to-end
(pra-pemrosesan → kamus → ekstraksi → Neo4j → inferensi → analisis jaringan; 49 tes unit lulus,
import Neo4j idempoten, 0 anomali graf, kueri uji inferensi 32/32). Yang tersisa adalah pekerjaan
yang **harus dilakukan manusia**: meninjau dan membekukan kamus, anotasi manual, keputusan ambang,
telaah kewajaran, screenshot, dan penulisan bab.

Rincian per anggota: [Agil](tugas/1-agil.md) · [Andie](tugas/2-andie.md) ·
[Pradipta](tugas/3-pradipta.md) · [Hisyam](tugas/4-hisyam.md) · [Maulana](tugas/5-maulana.md)

## Minggu 1 — Sen 7 s.d. Min 13 Des 2026 (WAJIB SELESAI MINGGU INI)

| Anggota | Fokus minggu ini | Tenggat |
| --- | --- | --- |
| 1. Agil | Periksa hasil preprocess & 494 lowongan non-IT yang dikeluarkan; tinjau `technology.csv`; bagikan template anotasi | Kamus → Pradipta **Kam 10 Des**; anotasi berjalan |
| 2. Andie | Putuskan penempatan domain; perluas alias skill; **anotator A** (100 entri) | Kamus → Pradipta **Kam 10 Des**; anotasi **Min 13 Des** |
| 3. Pradipta | Periksa evidence (dev saja); gabungkan perubahan kamus; **bekukan kamus** `kamus-v2-final` | **Kam 10 Des** |
| 4. Hisyam | Neo4j: import ×2, integrity, infer; **tetapkan ambang skill inti** (`TODO(human)`); tambah kueri uji; import ulang kamus final | Ambang **Jum 11 Des**; import final **Sab 12 Des** |
| 5. Maulana | Jalankan & periksa analisis jaringan; **anotator B** (100 entri); siapkan reviewer kewajaran | Anotasi **Min 13 Des** |

Ketergantungan: kamus beku (Kamis) → ekstraksi final → import Neo4j final (Sabtu) → analisis
jaringan final & skor evaluasi (Minggu 2). Split evaluasi sudah dibekukan dan **tidak** boleh
dibuat ulang.

## Minggu 2 — Sen 14 s.d. Min 20 Des 2026

| Anggota | Fokus |
| --- | --- |
| 1. Agil | Kesepakatan anotator → adjudikasi → `eval-score` (split test); bab pra-pemrosesan & evaluasi |
| 2. Andie | Ikut adjudikasi; bab skema + gambar skema Neo4j |
| 3. Pradipta | Kelengkapan kamus final & analisis galat dari `errors.csv`; bab ekstraksi |
| 4. Hisyam | Perbaiki aturan skill pelengkap (normalisasi hub); screenshot inferensi; bab Neo4j & inferensi |
| 5. Maulana | `network --write-neo4j` final; telaah kewajaran komunitas; screenshot Browser/Bloom; bab hasil |

## Kepemilikan berkas

| Anggota | Kode | Data/kamus | Tes |
| --- | --- | --- | --- |
| Agil | `text.py`, `preprocess.py`, `data.py`, `evaluate.py` | `technology.csv`, raw `resource/`, `data/annotation/split.csv`, template anotasi | `test_text_preprocess.py`, `test_evaluate.py`, `test_data.py` |
| Andie | `taxonomy.py` | `domain.csv`, `skill.csv` | `test_taxonomy.py` |
| Pradipta | `extract.py` | `jobrole.csv` | `test_extract.py` |
| Hisyam | `graphdb.py`, `inference.py`, `cypher/00,01,10,20` | `kueri_uji_inferensi.csv`, `compose.yaml` | `test_graphdb_inference.py`, `test_cli.py` |
| Maulana | `network.py`, `cypher/40-visualisasi.cypher` | — | `test_network.py` |
| Bersama | `__main__.py` (CLI), `scripts/run_pipeline.ps1`, `scripts/build_member_zips.py` | | |

## Paket zip

`scripts/build_member_zips.py` membuat `dist/pembagian/`:

- `0-FP-RSBP-lengkap.zip` — repo lengkap untuk integrasi.
- `1-Agil-…zip` s.d. `5-Maulana-…zip` — berkas milik anggota + berkas pendukung yang dibutuhkan
  untuk menjalankan tahapnya + `TUGAS-<Nama>.md` di root zip. Setiap zip bisa diuji sendiri.

Setelah ada perubahan (mis. kamus beku), jalankan pipeline lalu buat ulang zip:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\run_pipeline.ps1
.\.venv\Scripts\python.exe scripts\build_member_zips.py
```

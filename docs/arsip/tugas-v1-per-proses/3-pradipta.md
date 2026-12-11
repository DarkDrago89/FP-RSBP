# Tugas 3 — Pradipta: Ekstraksi Entitas + JobRole + Co-occurrence

## ✅ Fokus MINGGU INI (Sen 7 – Min 13 Des 2026) — wajib selesai

Kamu pemegang **pembekuan kamus**. Setelah Kamis, kamus tidak diubah lagi agar evaluasi
tertahan valid dan Hisyam/Maulana bisa menjalankan versi final.

- [ ] Jalankan `rsbp extract` dan `python -m unittest tests.test_extract -v`.
- [ ] Periksa 30–50 evidence acak di `data/processed/evidence.csv` (hanya entri split **dev** atau
      di luar split): cari salah cocok (mis. kata kerja "react"/"excel", alias pendek Go/R/C).
- [ ] Kumpulkan perubahan alias dari Agil (Technology) dan Andie (Skill/Domain), tambahkan, lalu
      **bekukan kamus Kamis 10 Des**: ubah `RULE_VERSION` di `src/rsbp/extract.py` menjadi
      `kamus-v2-final`, jalankan `rsbp extract`, kabari tim.
- [ ] Tinjau aturan JobRole di `jobrole.csv` (urutan `priority`, pola judul).

## 📅 Minggu 2 (14 – 20 Des)

- [ ] Ukur kelengkapan kamus final (persentase entri tanpa entitas per sumber) untuk laporan.
- [ ] Analisis galat dari `reports/evaluation/errors.csv` (setelah Agil menjalankan `eval-score`).
- [ ] Tulis bab ekstraksi (draf di bawah).

## Tanggung jawab

| Bagian | Keluaran |
| --- | --- |
| Pencocokan | Kamus alias dengan word boundary khusus teknologi; Java tidak cocok di dalam JavaScript |
| JobRole | Aturan peran: judul lowongan → sebutan eksplisit di kalimat → domain dominan → `Unknown` |
| Graf | `nodes.csv`, `edges.csv`, `evidence.csv` di `data/processed/` |
| Tambahan | Kelengkapan kamus = persentase entri tanpa entitas |

## Berkas milik

- `src/rsbp/extract.py` — `Extractor`, `assign_role`, `uses_tech_pairs`, `extract_corpus`, `unmapped_terms`
- `resource/dictionaries/jobrole.csv` — 23 peran, prioritas, domain (`REQUIRES_DOMAIN`), pola judul
- `tests/test_extract.py`
- Keluaran: `data/processed/evidence.csv`, `entry_predictions.csv`, `nodes.csv`, `edges.csv`,
  `reports/extraction/summary.json`

## Menjalankan

```powershell
.\.venv\Scripts\python.exe -m rsbp extract
.\.venv\Scripts\python.exe -m rsbp unmapped --top 80   # istilah sering di entri tanpa entitas (tanpa split test)
.\.venv\Scripts\python.exe -m unittest tests.test_extract -v
```

## Hasil saat ini (kamus-v1, terukur)

| Sumber | Entri | Tanpa entitas |
| --- | ---: | ---: |
| Mendeley (primer) | 776 | 30,4% |
| Jobstreet (deskripsi) | 4.672 | 39,2% |
| Workbook – Jobstreet | 2.918 | 37,5% |
| Glints / LinkedIn / Techinasia / workbook Glints (daftar tag) | 1.374 | 0–3,4% |
| **Total** | **9.740** | **32,7%** |

- 21.650 penyebutan (12.483 Skill, 9.167 Technology); 205 dari 235 teknologi dan 80/80 skill muncul.
- 78 penyebutan alias pendek (Go/R/C) lolos aturan konteks daftar bahasa pemrograman.
- Penetapan JobRole: 7.915 entri dari judul, 75 sebutan eksplisit di kalimat, 740 dari domain
  dominan, 1.010 `Unknown`. Peran dari domain dominan adalah **heuristik**, bukan ground truth.
- Relasi hasil agregasi: `REQUIRES_SKILL` 901, `USES_TECH` 1.275, `CO_OCCURS_WITH` 8.481.

## Draf bab laporan: Ekstraksi dan Normalisasi Entitas

Ekstraksi bersifat rule-based. Semua alias dikompilasi menjadi satu ekspresi reguler yang mencoba
alias terpanjang lebih dulu, dengan batas token khusus teknologi `(?<![\w.#+])alias(?![\w#+])`.
Akibatnya "Java" tidak cocok di dalam "JavaScript", "JS" tidak cocok di dalam "Node.js", ".NET"
tidak cocok di dalam "ASP.NET" (yang dipetakan ke .NET lewat alias sendiri), dan "C" tidak cocok di
dalam "C++"/"C#". Alias pendek ambigu (Go, R, C) hanya diterima bila muncul sebagai item daftar
(diapit koma/garis miring/"and/or/dan/atau") **dan** entri memuat bahasa pemrograman lain;
"go-live" ditolak. Kata bermakna ganda ditolak bila diikuti pola tertentu (mis. "excel in",
"react to", "reporting to").

JobRole ditentukan berurutan: (1) judul lowongan (prioritas peran spesifik di atas peran generik;
Full Stack di atas Backend), (2) sebutan peran eksplisit di kalimat yang memuat kata benda peran
(developer, engineer, analyst, …), (3) domain dominan dari entitas yang ditemukan, bila unik,
(4) `Unknown`. Karena role dari domain dominan diturunkan dari skill, role tersebut tidak dipakai
sebagai ground truth untuk menilai skill.

Co-occurrence dihitung satu kali per pasangan unik per entri dan disimpan sekali dalam urutan
kanonis. Seluruh penyebutan tetap tercatat di `evidence.csv` beserta alias, span, posisi mentah
(`raw_start`/`raw_end`), metode, dan versi aturan.

Kelengkapan kamus: 32,7% entri tidak menghasilkan entitas. Isinya didominasi kualifikasi
pendidikan, deskripsi perusahaan, dan tanggung jawab umum — bukan otomatis kegagalan ekstraksi.

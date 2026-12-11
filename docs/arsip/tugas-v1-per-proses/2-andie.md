# Tugas 2 — Andie: Kamus Skill + Domain + Taksonomi

## ✅ Fokus MINGGU INI (Sen 7 – Min 13 Des 2026) — wajib selesai

Kamus dan taksonomi dipakai oleh ekstraksi (Pradipta), inferensi (Hisyam), dan label komunitas
(Maulana), jadi harus **dibekukan Kamis 10 Des**.

- [ ] Jalankan `rsbp check-taxonomy` dan `python -m unittest tests.test_taxonomy -v`.
- [ ] Putuskan penempatan domain yang bisa diperdebatkan (lihat "Sisa pekerjaan" di bawah);
      tambah/ubah alias skill dwibahasa dari `rsbp unmapped` (tanpa melihat split test).
- [ ] Serahkan perubahan kamus ke Pradipta paling lambat **Kamis 10 Des**.
- [ ] Jadi **anotator A**: isi `data/annotation/anotasi_A.csv` (100 entri) sampai **Min 13 Des**.

## 📅 Minggu 2 (14 – 20 Des)

- [ ] Ikut adjudikasi perbedaan anotasi bersama Agil.
- [ ] Tulis bab skema + gambar skema dari Neo4j Browser (`CALL db.schema.visualization()`).

## Tanggung jawab

| Bagian | Keluaran |
| --- | --- |
| Kamus Skill dwibahasa | `resource/dictionaries/skill.csv`: nama baku, alias Indonesia, alias Inggris, domain (`PART_OF`) |
| Domain & subdomain | `resource/dictionaries/domain.csv`: 55 domain, 3 tingkat, induk (`ISA`) |
| Taksonomi | Rantai `ISA` (Laravel → Backend Framework → Backend → Software Development) dan pemetaan `PART_OF` |
| Tambahan | Cek taksonomi bebas siklus; menulis bab skema |

## Berkas milik

- `src/rsbp/taxonomy.py` — pemuat kamus, `check_knowledge` (nama ganda, alias bentrok, induk
  tidak dikenal, level tidak konsisten, siklus `ISA` dengan DFS tiga warna)
- `resource/dictionaries/domain.csv`, `resource/dictionaries/skill.csv`
- `tests/test_taxonomy.py`

## Menjalankan

```powershell
.\.venv\Scripts\python.exe -m rsbp check-taxonomy
.\.venv\Scripts\python.exe -m unittest tests.test_taxonomy -v
```

## Hasil saat ini (terukur)

| Ukuran | Nilai |
| --- | ---: |
| Domain (level 1 / 2 / 3) | 55 (6 / 19 / 30) |
| Skill | 80 |
| Technology (dari kamus Agil) | 235 |
| Alias unik (Skill + Technology) | ±1.350 |
| Relasi `ISA` / `PART_OF` / `REQUIRES_DOMAIN` | 292 / 80 / 46 |
| Siklus `ISA` | **0** |
| Alias yang menunjuk dua entitas | **0** |
| Teknologi dengan rantai ISA 3 langkah / 2 langkah | 202 / 33 |

Validator terbukti menangkap kesalahan: saat penyusunan, `Office Tool` sempat berlevel 3 di bawah
domain level 1 dan langsung ditolak; nama `IT Support` dipakai sebagai Domain dan JobRole sekaligus
sehingga peran diganti menjadi `IT Support Specialist`.

## Draf bab laporan: Skema Semantic Network

**Label simpul.** Empat label sesuai proposal; identitas setiap simpul adalah pasangan
`(label, name)` dan dijaga constraint keunikan `name` per label.

| Label | Jumlah | Contoh |
| --- | ---: | --- |
| JobRole | 23 | Backend Developer, Data Analyst, QA Engineer |
| Domain | 55 | Backend, Data Analytics, Backend Framework |
| Skill | 80 | Perancangan API, Manajemen Basis Data, Analisis Data |
| Technology | 235 | Laravel, PostgreSQL, Docker, Python |

**Relasi.**

| Relasi | Arah | Asal | Properti |
| --- | --- | --- | --- |
| `ISA` | Technology/Domain → Domain | Kurasi taksonomi | — |
| `PART_OF` | Skill → Domain | Kurasi kamus skill | — |
| `REQUIRES_DOMAIN` | JobRole → Domain | Aturan peran (kurasi) | — |
| `REQUIRES_SKILL` | JobRole → Skill | Agregasi entri | `frequency`, `frequency_primary`, `explicit_frequency` |
| `USES_TECH` | JobRole/Skill → Technology | Agregasi entri / pola "skill + menggunakan + teknologi" | `frequency` |
| `CO_OCCURS_WITH` | Skill/Technology ↔ Skill/Technology | Satu pasangan unik per entri, disimpan sekali dengan urutan kanonis | `weight` |

**Taksonomi tiga tingkat.** Level 1 (6 domain akar: Software Development, Data & AI,
Infrastructure & Operations, Design, Business & Management, Professional Skills), level 2
(19 bidang, mis. Backend, Database, DevOps), level 3 (30 kategori teknologi, mis. Backend
Framework, Relational Database). Teknologi lintas bidang diberi lebih dari satu induk
(mis. Kotlin `ISA` Programming Language dan Mobile Development) sehingga taksonomi berupa
*tangled hierarchy* yang tetap asiklik. `ISA` di sini adalah kategori praktis untuk pewarisan,
bukan subsumption OWL yang sudah divalidasi formal.

**Kamus dwibahasa.** Setiap skill memiliki alias Indonesia dan Inggris (mis. Manajemen Basis Data:
"pengelolaan database", "database management"). Nama teknologi tidak dijadikan Skill
(Technology = alat/bahasa/framework; Skill = kemampuan), dan validator menolak nama yang sama
di kedua label.

## Sisa pekerjaan (perlu penilaian manusia)

- [ ] Tinjau penempatan domain yang bisa diperdebatkan (dicatat di `domain.csv`): Database di
      bawah Data & AI (bukan Software Development), CMS di bawah Backend, Office Tool di bawah
      Professional Skills. Ubah bila tim sepakat lain, lalu jalankan ulang `check-taxonomy`.
- [ ] Rapikan bab skema di laporan akhir (gambar skema dari Neo4j Browser: `CALL db.schema.visualization()`).

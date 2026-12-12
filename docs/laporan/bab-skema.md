# Draf Bab — Skema Semantic Network

Penulis bagian: Andie. Angka diambil dari Neo4j sesudah impor final kamus beku v2
(12 Desember 2026, `import_version 75bd87253a232b1d`) dan dicocokkan dengan keluaran
`scripts/gambar_skema.py` (`reports/skema_neo4j.md`).

## 3.4 Skema Semantic Network

**Label simpul.** Ada empat label sesuai proposal. Identitas setiap simpul adalah pasangan
`(label, name)` yang dijaga oleh constraint keunikan `name` per label.

| Label | Jumlah | Contoh |
| --- | ---: | --- |
| JobRole | 23 | Backend Developer, Data Analyst, QA Engineer |
| Domain | 55 | Backend, Data Analytics, Backend Framework |
| Skill | 90 | Perancangan API, Manajemen Basis Data, Rekayasa Data |
| Technology | 294 | Laravel, PostgreSQL, Docker, Python |

**Relasi.**

| Relasi | Asal → Tujuan | Jumlah | Asal data | Properti |
| --- | --- | ---: | --- | --- |
| `ISA` | Technology → Domain | 302 | Kurasi taksonomi | — |
| `ISA` | Domain → Domain | 49 | Kurasi taksonomi | — |
| `PART_OF` | Skill → Domain | 90 | Kurasi kamus skill | — |
| `REQUIRES_DOMAIN` | JobRole → Domain | 46 | Aturan peran (kurasi) | — |
| `REQUIRES_SKILL` | JobRole → Skill | 988 | Agregasi entri | `frequency`, `frequency_primary`, `explicit_frequency` |
| `USES_TECH` | JobRole → Technology | 1.059 | Agregasi entri | `frequency` |
| `USES_TECH` | Skill → Technology | 336 | Pola "skill + menggunakan + teknologi" | `frequency` |
| `CO_OCCURS_WITH` | Skill/Technology ↔ Skill/Technology | 10.087 | Satu pasangan unik per entri | `weight` |

![Skema semantic network di Neo4j](../../reports/figures/skema_neo4j.png)

*Gambar 3.x. Skema yang diambil dari Neo4j (`db.schema.visualization()` beserta jumlah relasi per
pasangan label). `CO_OCCURS_WITH` disimpan sekali per pasangan dengan urutan kanonis, sehingga
panahnya hanya menunjukkan arah penyimpanan. Secara makna relasi ini tak berarah. Rinciannya:
Skill–Skill 2.115, Skill–Technology 4.663, Technology–Technology 3.309.*

**Taksonomi tiga tingkat.**
- Level 1 terdiri atas 6 domain akar: Software Development, Data & AI, Infrastructure &
  Operations, Design, Business & Management, dan Professional Skills.
- Level 2 terdiri atas 19 bidang, misalnya Backend, Database, dan DevOps.
- Level 3 terdiri atas 30 kategori teknologi, misalnya Backend Framework dan Relational Database.

Sebanyak 248 teknologi mempunyai rantai `ISA` tiga langkah sampai ke domain akar, dan 39 teknologi
dua langkah. Contohnya Laravel → Backend Framework → Backend → Software Development.

Teknologi lintas bidang diberi lebih dari satu induk, misalnya Kotlin `ISA` Programming Language
dan Mobile Development. Karena itu taksonominya berupa *tangled hierarchy* yang tetap asiklik:
validator DFS tiga warna menemukan 0 siklus. `ISA` di sini adalah kategori praktis untuk pewarisan,
bukan subsumption OWL yang divalidasi secara formal.

**Kamus dwibahasa.** Setiap skill mempunyai alias Indonesia dan Inggris. Contohnya Basis Data
NoSQL dikenali dari "database non-relasional" dan "NoSQL databases", sedangkan Pengembangan
Perangkat Lunak dikenali dari "pengembangan sistem" dan "system development". Nama teknologi
tidak dijadikan Skill (Technology = alat/bahasa/framework, Skill = kemampuan). Validator menolak
nama yang sama di dua label dan alias yang menunjuk dua entitas. Kamus gabungan saat ini memuat
1.579 alias tanpa bentrok.

**Keputusan penempatan yang bisa diperdebatkan.** Database diletakkan di bawah Data & AI, CMS di
bawah Backend, dan Office Tool di bawah Professional Skills. Alasannya dicatat di
`docs/review/tinjauan-andie.md`. Intinya, peran yang membutuhkan basis data menunjuk domain
Database secara langsung, sehingga posisi induknya tidak mengubah hasil inferensi teknologi implisit.

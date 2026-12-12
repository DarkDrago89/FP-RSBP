# Tinjauan evidence per irisan dan perubahan kamus v2 (12 Des 2026)

Tahap **knowledge acquisition** pembagian v2: setiap irisan meninjau 30 evidence acak dari peran
irisannya, lalu mengusulkan perubahan kamus untuk domain miliknya. Semua sampel dan pengecekan alias
memakai entri **non-test** (dev atau di luar split). Split test tidak dipakai untuk menyetel kamus.

## Cara sampel diambil

- Populasi: baris `evidence.csv` berlabel Skill/Technology yang punya span, dari entri yang perannya
  termasuk irisan tersebut dan bukan split test.
- Sampel: 30 baris per irisan dengan `random.Random("tinjau-<anggota>-42")`.
- Putusan per baris: `benar`, `meragukan`, atau `salah`, dicatat di
  `data/annotation/tinjauan_evidence/sampel_evidence_irisan.csv` (kolom `putusan`, `catatan`).

> Ini tinjauan cepat oleh **satu** peninjau untuk menemukan pola salah cocok. Hasilnya **bukan**
> estimasi precision resmi; precision resmi datang dari anotasi silang dua anotator manusia.

| Irisan (anggota) | Benar | Meragukan | Salah |
| --- | ---: | ---: | ---: |
| Data & Bisnis (Agil) | 28 | 0 | 2 |
| Web & Desain (Andie) | 28 | 1 | 1 |
| Data Engineering & AI (Pradipta) | 27 | 1 | 2 |
| Infrastruktur & Keamanan (Hisyam) | 28 | 1 | 1 |
| Rekayasa PL & Enterprise (Maulana) | 26 | 2 | 2 |
| **Total** | **137** | **5** | **8** |

## Pola salah cocok dan perbaikannya

Jumlah = entri non-test yang memuat istilah itu, diukur sebelum perubahan.

| Pola | Contoh konteks | Jumlah | Pemilik domain | Perbaikan |
| --- | --- | ---: | --- | --- |
| `programming` di "X (Programming Language)" terbaca Pengembangan Perangkat Lunak | "Python (**Programming** Language), Software Troubleshooting" | 141 | Maulana | Aturan konteks `NEGATIVE_FOLLOW`: `programming` ditolak bila diikuti `language(s)` |
| `data-driven` / `data driven` terbaca Analisis Data | "communicative, collaborative, **data-driven**" | 95 | Agil | Alias dibuang dari Analisis Data |
| `scalable` terbaca Optimasi Performa Aplikasi | "developing **scalable** AI solutions" | 83 | Maulana | Alias dibuang (kata benda `scalability` tetap) |
| `web service` di "amazon web service" terbaca Perancangan API | "react **amazon web service** aws javascript" | 10 | Andie (temuan) → Hisyam (AWS) | Alias `amazon web service` ditambah ke AWS; pencocokan terpanjang menang |
| `crm` dipetakan ke Sistem ERP | "integrate with downstream tools like **crm**, dashboards" | 17 | Maulana | Skill baru **Sistem CRM** (Enterprise Systems); `crm` dipindah dari Sistem ERP |

## Istilah yang terlewat

| Istilah | Jumlah | Pemilik domain | Tindakan |
| --- | ---: | --- | --- |
| SageMaker | 7 | Pradipta | Teknologi baru Amazon SageMaker (ML Library) |
| Amazon EMR | 4 | Pradipta | Teknologi baru (Big Data & Pipeline Tool) |
| Cloudera | 3 | Pradipta | Teknologi baru (Big Data & Pipeline Tool) |
| AWS Glue | 2 | Pradipta | Teknologi baru (Big Data & Pipeline Tool) |
| Vertex AI | 1 | Pradipta | Teknologi baru (ML Library); sebelumnya hanya `ai` → Kecerdasan Buatan |
| SourceTree | 2 (primer) | Hisyam | Teknologi baru (Version Control) |
| Visio | 2 | Agil | Teknologi baru Microsoft Visio (Office Tool) |
| `spps` (typo SPSS) | 2 | Agil | Alias SPSS |
| GA4 | 1 | Agil | Alias Google Analytics |
| antivirus | 5 (primer) | Hisyam | Tidak ditambah: sudah alias Keamanan Informasi (`check-taxonomy` menolak alias ganda) |
| Fortinet, Proxmox, Notion | 0 | – | Tidak ditambah (tidak muncul di korpus non-test) |

## Pola judul peran (R5, Pradipta)

Diambil dari judul dokumen yang perannya masih Unknown di entri non-test.

| Peran | Pola baru | Contoh judul |
| --- | --- | --- |
| Data Analyst | `data analist`, `statistician` | "Data Analist", "Statistician" |
| Data Engineer | `data architect`, `data architecture` | "Data Architect - Insurance" |
| Data Scientist | `data sciene` | "Data Sciene Engineer" (typo) |
| Software Engineer | `software architect` | "Software Architect" |
| IT Consultant | `solutions architect` | "Solutions Architect" (pola lama `solution architect` tidak cocok dengan bentuk jamak) |
| Network & System Administrator | `data center` | "Data Center Officer", "Data Center (Server) Operation" |

Kasus negatif diuji (`test_non_role_titles_give_no_role`): "Admin Gudang", "Data Protection Officer",
"Data Compliance Support", dan "Sales Executive" tetap Unknown.

Catatan untuk tim: "Data Center Facility Engineer" ikut menjadi Network & System Administrator, padahal
peran itu lebih ke fasilitas fisik (listrik, pendingin). Ini satu dokumen; dibiarkan dan dicatat.

## Dampak setelah `rsbp extract`

| Ukuran | Sebelum | Sesudah |
| --- | ---: | ---: |
| Teknologi / Skill di kamus | 287 / 89 | 294 / 90 |
| Entri tanpa entitas (semua) | 31,47% | 31,91% |
| Entri tanpa entitas (primer) | 29,25% | 29,38% |
| Entri Unknown | 980 | 914 |
| Evidence Skill/Technology | 22.902 | 22.464 |
| Entri split test yang berubah peran | – | 0 |

Kenaikan kecil "tanpa entitas" adalah konsekuensi membuang alias generik: presisi naik, cakupan sedikit
turun. Dari 119 entri yang berubah peran, 116 berasal dari pola judul baru (judul menang atas domain
dominan sesuai urutan R5). Tiga sisanya berubah lewat domain dominan karena alias generik dibuang
(dua menjadi Unknown, satu menjadi AI/ML Engineer).

Gerbang `rsbp check-taxonomy` (Andie): 0 siklus ISA dan 0 nama ganda antarlabel. Kamus dibekukan
dengan versi impor Neo4j `75bd87253a232b1d`.

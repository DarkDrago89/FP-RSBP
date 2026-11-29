# Desain dan rencana implementasi awal

Tanggal: 29 November 2026. Pengguna menyetujui **Python CLI + Neo4j + NetworkX**.
Pengguna kemudian mengizinkan commit per fitur setelah setup. Push dan sub-agent tidak diizinkan.

## Alternatif yang dipertimbangkan

| Pilihan | Manfaat | Biaya |
| --- | --- | --- |
| Python CLI + Neo4j + NetworkX, dipilih | Audit dan tes berjalan tanpa database; seluruh metrik proposal tersedia di Python | Perlu menjaga proyeksi Python sesuai edge Neo4j |
| Python CLI + Neo4j GDS dari awal | Analitik berjalan langsung di Neo4j | Plugin dan kompatibilitas versi menambah kebutuhan setup |
| Notebook + Neo4j | Mudah untuk eksplorasi interaktif | Perlu disiplin ekstra agar urutan eksekusi dan hasil dapat diulang |

Tidak membuat UI, scraper, embedding, LLM, GraphRAG, atau layanan API.
NetworkX merupakan pustaka analisis jaringan terkait yang diperbolehkan batasan 1.5.3.
GDS dapat ditambahkan bila diperlukan, dengan versi dan konfigurasi bobot yang eksplisit.

## Alur yang akan dibangun

```mermaid
flowchart LR
    A[Mendeley v3: kalimat dan provenance] --> B[Audit data]
    B --> C[Normalisasi dan pencocokan kamus]
    C --> D[Tabel entitas dan evidence]
    D --> E[Agregasi relasi]
    E --> F[Neo4j dan kueri inferensi]
    E --> G[NetworkX: centrality dan Louvain]
    C --> H[Evaluasi manual tertahan]
    F --> H
    G --> H
```

Setup saat ini berhenti pada environment, audit CSV utama, pengecekan koneksi,
constraint Neo4j, dokumentasi, dan skill. Diagram menjelaskan pipeline penelitian
yang akan dilanjutkan, bukan klaim pipeline tersebut sudah selesai.

## Kontrak data dan graf

Input utama `resource/mendeley/zzy8v7ggkz-v3/job_sentences.csv`.
Raw tidak diubah. Output turunan masuk `data/processed/` dan `reports/`.
CSV lain dan workbook lokal hanya bahan eksplorasi terpisah sampai perubahan cakupan disetujui.
`sent_id` menjadi referensi evidence; `posting_id_inferred` tetap ditandai hasil inferensi.

Empat label dan relasi sesuai proposal:

| Relasi | Asal | Tujuan | Dasar |
| --- | --- | --- | --- |
| `ISA` | Technology/Domain | Domain | Taksonomi kurasi; arah khusus ke umum |
| `PART_OF` | Skill | Domain | Pemetaan skill ke bidang |
| `REQUIRES_DOMAIN` | JobRole | Domain | Aturan klasifikasi peran |
| `REQUIRES_SKILL` | JobRole | Skill | Agregasi kalimat dengan role dan skill |
| `USES_TECH` | JobRole/Skill | Technology | Bukti eksplisit atau aturan yang tercatat |
| `CO_OCCURS_WITH` | Skill/Technology | Skill/Technology | Satu pasangan unik per kalimat |

Nama bahasa/tool/framework menjadi Technology, misalnya PostgreSQL; kemampuan menjadi Skill,
misalnya perancangan basis data. Satu kalimat dapat menyebut keduanya dengan evidence berbeda.
Kategori dan subkategori menjadi Domain. Hindari membuat nama teknologi yang sama menjadi
Skill hanya karena muncul dalam frasa kebutuhan.

`name` unik per label. Simpan identitas sebagai pasangan `(label, name)`, bukan nama saja.
`frequency` dan `weight` dihitung ulang dari evidence unik lalu di-SET saat import;
jangan menaikkan nilainya setiap rerun. Tabel evidence memuat asal dataset, `sent_id`,
span teks, versi aturan, jenis sumber relasi (ekstraksi/kurasi/inferensi), dan role evidence.
Evidence tetap berupa tabel pendamping sehingga tidak perlu menambah label kelima.

`ISA` mengikuti kategori praktis proposal; jangan menyebut semua tautan teknologi–bidang
sebagai subsumption OWL yang sudah tervalidasi. Taksonomi harus tanpa siklus.
Inferensi domain memperluas kandidat teknologi, tidak membuktikan iklan meminta semuanya.
Simpan hasil inferensi terpisah dari bukti eksplisit atau hitung saat kueri.

Proyeksi analitik hanya Skill/Technology dan CO_OCCURS_WITH, undirected tanpa self-loop.
Degree/closeness/betweenness awal memakai graf tak berbobot; PageRank dan Louvain memakai
frekuensi sebagai strength. Jika shortest path berbobot ditambahkan, gunakan inverse strength
sebagai jarak dan laporkan varian tersebut terpisah. Louvain memakai `seed=42`.

## Urutan fitur berikutnya

| Fitur | Keluaran dan penerimaan |
| --- | --- |
| 1. Kurasi kamus dan anotasi | Alias bilingual, domain, skill vs technology, aturan role, split pengembangan/evaluasi disimpan sebelum tuning |
| 2. Ekstraksi dan evidence | Kasus Java/JavaScript, C++, C#, .NET, Node.js, alias pendek, dan tanpa entitas diuji; provenance tetap terhubung |
| 3. Agregasi dan import | CSV node/edge/evidence; import parameterized dan idempotent; bobot tidak bertambah saat input sama diulang |
| 4. Inferensi | Pewarisan domain, kandidat teknologi, skill inti dengan ambang terdokumentasi, skill pelengkap; contoh benar/salah dari anotasi |
| 5. Analisis jaringan | Empat centrality dan Louvain; komponen terpisah, isolates, bobot, seed dan sensitivitas dijelaskan |
| 6. Evaluasi dan laporan | Precision/recall/F1, coverage, anomali graf, ketepatan kueri dan review komunitas; tanpa skor buatan |

Setiap fitur adalah calon unit commit terpisah **hanya jika pengguna meminta commit**.
Satu permintaan tugas boleh menghasilkan beberapa commit fitur. Push dilakukan pengguna.

## Pemeriksaan setup

- Audit file utama dapat dijalankan tanpa Neo4j dan menolak struktur/ID/teks rusak.
- Audit mempertahankan semua kalimat serta flag dan menampilkan hitungan terukur.
- Tes menggunakan fixture kecil; tidak memasukkan seluruh dataset menjadi golden test.
- Konfigurasi Neo4j mengikat port hanya ke localhost, memakai password lokal dan volume persisten.
- Pemeriksaan koneksi hanya membaca database. Constraint diterapkan melalui berkas Cypher.
- Dokumentasi membedakan keberhasilan tes lokal dengan integrasi database yang benar-benar dijalankan.

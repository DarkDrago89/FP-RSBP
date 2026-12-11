# Panduan Kueri Penjelasan di Neo4j (Explanation & Justification)

Diperbarui 11 Desember 2026. Dokumen ini menjelaskan cara **memasukkan data ke Neo4j**, cara **memasukkan dan menjalankan kueri penjelasan** di Neo4j Browser, dan cara membaca hasilnya. Semua kueri disalin persis dari `cypher/50-penjelasan.cypher`, dan contoh hasilnya diambil langsung dari database (graf integrasi kamus Agil + Andie).

| Berkas | Isi |
| --- | --- |
| `cypher/50-penjelasan.cypher` | 5 kueri tabel `jelaskan_*` + 3 kueri gambar `graf_*` |
| `scripts/cek_kueri_penjelasan.py` | Mencocokkan jawaban Neo4j dengan `rsbp explain` (hasil terakhir: 23 peran, 292 pasangan, **0 beda**) |
| `rsbp explain` | Penjelasan yang sama ditambah **kalimat lowongan asli** (yang tidak ada di Neo4j) |

## 1. Memasukkan data ke Neo4j

### 1.1 Nyalakan Neo4j (sekali per sesi)

1. Buka **Docker Desktop** dan tunggu sampai statusnya *running*.
2. Dari root repo `FP-RSBP`, pastikan ada berkas `.env` berisi `NEO4J_PASSWORD=...`. Kalau belum ada, buat password acak (perintah ini tidak menimpa `.env` yang sudah ada):

```powershell
.\.venv\Scripts\python.exe -c "import secrets; from pathlib import Path; p=Path('.env'); p.open('x', encoding='utf-8').write('NEO4J_PASSWORD=' + secrets.token_urlsafe(24) + '\n')"
```

3. Jalankan kontainer Neo4j 5.26 Community (port hanya terbuka di `127.0.0.1`):

```powershell
docker compose up -d
```

4. Muat password ke environment PowerShell. Password tidak dicetak ke layar dan tidak boleh dibagikan:

```powershell
$env:NEO4J_PASSWORD = (Get-Content -LiteralPath .env | Where-Object { $_.StartsWith('NEO4J_PASSWORD=') }).Substring(15)
.\.venv\Scripts\python.exe -m rsbp check-db      # harus: "connected": true
```

### 1.2 Bangun data dan impor (satu perintah)

```powershell
powershell -ExecutionPolicy Bypass -File scripts\run_pipeline.ps1
```

Skrip ini menjalankan praproses → validasi taksonomi → ekstraksi → **impor ke Neo4j dua kali** (uji idempoten) → cek keutuhan → inferensi + kueri uji → analisis jaringan (skor ditulis ke simpul). Untuk menjalankan per langkah:

```powershell
.\.venv\Scripts\python.exe -m rsbp preprocess
.\.venv\Scripts\python.exe -m rsbp extract
.\.venv\Scripts\python.exe -m rsbp import --twice     # MERGE + SET, aman diulang
.\.venv\Scripts\python.exe -m rsbp integrity          # harus 0 anomali
.\.venv\Scripts\python.exe -m rsbp infer              # kueri uji harus 32/32
.\.venv\Scripts\python.exe -m rsbp network --write-neo4j
```

Impor bersifat **idempoten**: menjalankan ulang tidak menggandakan simpul atau relasi. Relasi dari versi data lama dibersihkan otomatis lewat `import_version` (hash CSV). Setelah kamus dibekukan, cukup ulangi langkah 1.2.

### 1.3 Cek isi database

Di Neo4j Browser (langkah 2), jalankan:

```cypher
MATCH (n) RETURN labels(n)[0] AS label, count(*) AS jumlah ORDER BY label;
```

Hasil yang diharapkan saat ini: Domain 55, JobRole 23, Skill 89, Technology 287.

## 2. Membuka Neo4j Browser

1. Buka `http://localhost:7474` di browser.
2. *Connect URL*: `neo4j://localhost:7687`, *Username*: `neo4j`, *Password*: isi `NEO4J_PASSWORD` dari berkas `.env` milikmu sendiri.
3. Setiap anggota memakai Neo4j di laptopnya sendiri dengan data yang sama dari repo, karena databasenya tidak dibagikan.

## 3. Memasukkan kueri ke Neo4j Browser

1. **Set parameter sekaligus** dengan `:params`. Perintah ini mengganti semua parameter lama. Ambil `min_frequency` dari tabel ambang di bagian 4:

```
:params {role: 'Backend Developer', entity: 'Laravel', min_frequency: 26, min_share: 0.05, min_weight: 3, limit: 10}
```

   Periksa parameter aktif dengan `:params` tanpa argumen.
2. **Tempel satu kueri** dari bagian 5 atau 6 (satu blok `// name:` sampai tanda `;`) ke editor, lalu tekan **Ctrl+Enter**.
3. **Simpan untuk dipakai ulang.** Simpan kueri sebagai favorit atau *saved Cypher* (ikon bintang di editor) supaya tidak perlu menempel lagi. Cukup ganti `:params` untuk peran atau entitas lain.
4. **Ambil gambar.** Untuk kueri `graf_*`, pilih tampilan *Graph*, rapikan simpul dengan menyeret, lalu pakai ikon unduh pada frame hasil (ekspor PNG/SVG). Untuk kueri `jelaskan_*`, pakai tampilan *Table*.
5. Nama peran dan entitas harus **nama baku** dengan huruf besar-kecil yang sama. Kalau ragu, cari dulu: `MATCH (n:Technology) WHERE toLower(n.name) CONTAINS 'lara' RETURN n.name;`

## 4. Ambang skill inti per peran (untuk `min_frequency`)

Nilai ini dihitung oleh `core_skill_threshold()` (aturan R3, milik Agil) dari distribusi frekuensi. **Ambil ulang setelah kamus dibekukan** dengan `rsbp explain --role "<peran>" --teks` (baris R3) atau dari `reports/inference/distribusi_frekuensi.json`.

| Peran | min_frequency | min_share | Entri |
| --- | ---: | ---: | ---: |
| AI/ML Engineer | 12 | 0.05 | 618 |
| Backend Developer | 26 | 0.05 | 964 |
| Business Analyst | 6 | 0.05 | 76 |
| Cloud Engineer | 3 | 0.05 | 21 |
| Data Analyst | 20 | 0.05 | 1.805 |
| Data Annotator | 6 | 0.05 | 16 |
| Data Engineer | 21 | 0.05 | 984 |
| Data Scientist | 14 | 0.05 | 783 |
| Database Administrator | 3 | 0.05 | 60 |
| DevOps Engineer | 3 | 0.05 | 60 |
| ERP Developer | 5 | 0.05 | 171 |
| Frontend Developer | 9 | 0.05 | 504 |
| Full Stack Developer | 9 | 0.05 | 422 |
| IT Consultant | 4 | 0.05 | 215 |
| IT Support Specialist | 3 | 0.05 | 85 |
| Mobile Developer | 9 | 0.05 | 401 |
| Network & System Administrator | 3 | 0.05 | 58 |
| Project Manager | 5 | 0.05 | 70 |
| QA Engineer | 3 | 0.05 | 51 |
| Security Engineer | 3 | 0.05 | 59 |
| Software Engineer | 14 | 0.05 | 894 |
| UI/UX Designer | 3 | 0.05 | 76 |
| Web Developer | 8 | 0.05 | 337 |

`min_weight` = 3 dan `limit` = 10 untuk semua peran.

## 5. Kueri tabel `jelaskan_*`

### 5.1 `jelaskan_peran`

E5 - Ringkasan peran: jumlah entri (gabungan dan primer) dan domain yang dibutuhkan beserta rantainya. Rincian METODE penetapan peran (judul/kalimat/domain dominan) tidak disimpan di Neo4j; lihat `rsbp explain --role ...` (membaca entry_predictions.csv).

```cypher
MATCH (r:JobRole {name: $role})-[:REQUIRES_DOMAIN]->(d:Domain)
OPTIONAL MATCH p = (d)-[:ISA*0..]->(akar:Domain) WHERE NOT (akar)-[:ISA]->(:Domain)
RETURN r.name AS peran, r.frequency AS entri, r.frequency_primary AS entri_primer,
       d.name AS domain, [n IN nodes(p) | n.name] AS rantai
ORDER BY domain;
```

**Cara membaca.** Setiap baris adalah satu domain yang dibutuhkan peran (`REQUIRES_DOMAIN`) beserta rantainya sampai domain akar. `entri` adalah jumlah entri yang ditetapkan ke peran (dasar proporsi skill inti).

**Contoh nyata — Backend Developer**

```
:params {role: 'Backend Developer', min_frequency: 26, min_share: 0.05, min_weight: 3, limit: 10}
```

| peran | entri | entri_primer | domain | rantai |
| --- | --- | --- | --- | --- |
| Backend Developer | 964 | 54 | Backend | Backend → Software Development |
| Backend Developer | 964 | 54 | Database | Database → Data & AI |
| Backend Developer | 964 | 54 | Programming Language | Programming Language → Software Development |

### 5.2 `jelaskan_pewarisan`

E1 - Pewarisan domain: semua rantai dari entitas sampai domain akar. Technology naik lewat ISA; Skill masuk domain lewat PART_OF lalu naik lewat ISA.

```cypher
MATCH (e {name: $entity}) WHERE e:Technology OR e:Skill
MATCH p = (e)-[:ISA|PART_OF]->(:Domain)-[:ISA*0..]->(akar:Domain)
WHERE NOT (akar)-[:ISA]->(:Domain)
RETURN e.name AS entitas, labels(e)[0] AS jenis, [n IN nodes(p) | n.name] AS jalur, length(p) AS jarak
ORDER BY jarak DESC, jalur;
```

**Cara membaca.** Setiap baris adalah satu rantai dari entitas sampai domain akar. Teknologi dengan dua induk (mis. Kotlin) muncul dalam dua baris.

**Contoh nyata — Backend Developer + Laravel**

```
:params {role: 'Backend Developer', entity: 'Laravel', min_frequency: 26, min_share: 0.05, min_weight: 3, limit: 10}
```

| entitas | jenis | jalur | jarak |
| --- | --- | --- | --- |
| Laravel | Technology | Laravel → Backend Framework → Backend → Software Development | 3 |

### 5.3 `jelaskan_teknologi_implisit`

E2 - Teknologi implisit: apakah teknologi berada di bawah domain yang dibutuhkan peran (ISA*), dan apakah pernah disebut bersama peran (USES_TECH). Tanpa USES_TECH statusnya kandidat.

```cypher
MATCH (r:JobRole {name: $role}), (t:Technology {name: $entity})
OPTIONAL MATCH (r)-[:REQUIRES_DOMAIN]->(d:Domain)
OPTIONAL MATCH p = (t)-[:ISA*1..]->(d)
WITH r, t, p ORDER BY length(p)
WITH r, t, collect(p)[0] AS jalur_terpendek,
     collect(DISTINCT CASE WHEN p IS NOT NULL THEN last(nodes(p)).name END) AS domain_peran
OPTIONAL MATCH (r)-[u:USES_TECH]->(t)
WITH r, t, jalur_terpendek, domain_peran, coalesce(u.frequency, 0) AS bukti_eksplisit
RETURN t.name AS teknologi, r.name AS peran, domain_peran,
       CASE WHEN jalur_terpendek IS NULL THEN [] ELSE [n IN nodes(jalur_terpendek) | n.name] END AS jalur,
       bukti_eksplisit,
       CASE WHEN jalur_terpendek IS NULL THEN 'tidak disimpulkan'
            WHEN bukti_eksplisit = 0 THEN 'kandidat' ELSE 'eksplisit' END AS status,
       CASE WHEN jalur_terpendek IS NULL
              THEN t.name + ' tidak berada di bawah domain yang dibutuhkan ' + r.name
            WHEN bukti_eksplisit = 0
              THEN 'Hanya dari taksonomi: kandidat, bukan kebutuhan pasti'
            ELSE 'Di bawah domain peran DAN disebut bersama peran di ' + toString(bukti_eksplisit) + ' entri'
       END AS alasan;
```

**Cara membaca.** `status` = `eksplisit` (di bawah domain peran **dan** disebut bersama peran), `kandidat` (hanya dari taksonomi, **bukan kebutuhan pasti**), atau `tidak disimpulkan` (tidak berada di bawah domain peran). `jalur` adalah jalur ISA terpendek ke domain peran.

**Contoh nyata — Backend Developer + Laravel**

```
:params {role: 'Backend Developer', entity: 'Laravel', min_frequency: 26, min_share: 0.05, min_weight: 3, limit: 10}
```

| teknologi | peran | domain_peran | jalur | bukti_eksplisit | status | alasan |
| --- | --- | --- | --- | --- | --- | --- |
| Laravel | Backend Developer | Backend | Laravel → Backend Framework → Backend | 61 | eksplisit | Di bawah domain peran DAN disebut bersama peran di 61 entri |

**Contoh nyata — Cloud Engineer + Git**

```
:params {role: 'Cloud Engineer', entity: 'Git', min_frequency: 3, min_share: 0.05, min_weight: 3, limit: 10}
```

| teknologi | peran | domain_peran | jalur | bukti_eksplisit | status | alasan |
| --- | --- | --- | --- | --- | --- | --- |
| Git | Cloud Engineer | DevOps | Git → Version Control → DevOps | 0 | kandidat | Hanya dari taksonomi: kandidat, bukan kebutuhan pasti |

### 5.4 `jelaskan_skill_inti`

E3 - Skill inti: frekuensi REQUIRES_SKILL dan proporsinya dibandingkan dengan ambang. Skill yang tidak pernah muncul pada peran tetap dijawab (frekuensi 0) supaya ada penjelasan negatif.

```cypher
MATCH (r:JobRole {name: $role}), (s:Skill {name: $entity})
OPTIONAL MATCH (r)-[q:REQUIRES_SKILL]->(s)
WITH r, s, coalesce(q.frequency, 0) AS frekuensi
WITH r, s, frekuensi, toFloat(frekuensi) / r.frequency AS proporsi
RETURN s.name AS skill, r.name AS peran, frekuensi, r.frequency AS entri_peran, round(proporsi, 4) AS proporsi,
       $min_frequency AS ambang_frekuensi, $min_share AS ambang_proporsi,
       frekuensi >= $min_frequency AND proporsi >= $min_share AS skill_inti,
       CASE WHEN frekuensi >= $min_frequency AND proporsi >= $min_share THEN 'Memenuhi kedua ambang'
            WHEN frekuensi < $min_frequency AND proporsi < $min_share THEN 'Frekuensi dan proporsi di bawah ambang'
            WHEN frekuensi < $min_frequency THEN 'Frekuensi di bawah ambang'
            ELSE 'Proporsi di bawah ambang' END AS alasan;
```

**Cara membaca.** `skill_inti` bernilai true bila `frekuensi ≥ ambang_frekuensi` **dan** `proporsi ≥ ambang_proporsi`. Skill yang tidak pernah muncul pada peran tetap dijawab (frekuensi 0) supaya ada penjelasan negatif.

**Contoh nyata — QA Engineer + Pengujian Perangkat Lunak**

```
:params {role: 'QA Engineer', entity: 'Pengujian Perangkat Lunak', min_frequency: 3, min_share: 0.05, min_weight: 3, limit: 10}
```

| skill | peran | frekuensi | entri_peran | proporsi | ambang_frekuensi | ambang_proporsi | skill_inti | alasan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pengujian Perangkat Lunak | QA Engineer | 19 | 51 | 0.3725 | 3 | 0.05 | true | Memenuhi kedua ambang |

**Contoh nyata — Data Analyst + Debugging**

```
:params {role: 'Data Analyst', entity: 'Debugging', min_frequency: 20, min_share: 0.05, min_weight: 3, limit: 10}
```

| skill | peran | frekuensi | entri_peran | proporsi | ambang_frekuensi | ambang_proporsi | skill_inti | alasan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Debugging | Data Analyst | 0 | 1805 | 0.0 | 20 | 0.05 | false | Frekuensi dan proporsi di bawah ambang |

### 5.5 `jelaskan_pelengkap`

E4 - Pelengkap: skor = jumlah bobot CO_OCCURS_WITH dengan kebutuhan kuat peran (frekuensi >= ambang), peringkat dihitung di antara semua calon seperti aturan complementary (urut skor lalu nama).

```cypher
MATCH (r:JobRole {name: $role}), (y {name: $entity}) WHERE y:Skill OR y:Technology
CALL (r) {
  MATCH (r)-[q:REQUIRES_SKILL|USES_TECH]->(x) WHERE q.frequency >= $min_frequency
  MATCH (x)-[c:CO_OCCURS_WITH]-(z) WHERE (z:Skill OR z:Technology) AND c.weight >= $min_weight
  OPTIONAL MATCH (r)-[q2:REQUIRES_SKILL|USES_TECH]->(z)
  WITH z, x, c, q2 WHERE q2 IS NULL OR q2.frequency < $min_frequency
  WITH z, x, c ORDER BY x.name
  RETURN z.name AS nama, sum(c.weight) AS skor, collect(DISTINCT x.name) AS pemicu
}
WITH r, y, collect({nama: nama, skor: skor, pemicu: pemicu}) AS semua
WITH r, y, semua, head([s IN semua WHERE s.nama = y.name]) AS e
OPTIONAL MATCH (r)-[q3:REQUIRES_SKILL|USES_TECH]->(y)
WITH r, y, semua, e, coalesce(max(q3.frequency), 0) AS frekuensi_peran
WITH r, y, e, frekuensi_peran,
     CASE WHEN e IS NULL THEN null
          ELSE 1 + size([s IN semua WHERE s.skor > e.skor OR (s.skor = e.skor AND s.nama < e.nama)]) END AS peringkat
RETURN y.name AS entitas, r.name AS peran, frekuensi_peran, coalesce(e.skor, 0) AS skor, peringkat,
       coalesce(e.pemicu, [])[..5] AS karena,
       CASE WHEN frekuensi_peran >= $min_frequency THEN 'sudah kebutuhan kuat'
            WHEN e IS NOT NULL AND peringkat <= $limit THEN 'pelengkap'
            ELSE 'bukan pelengkap' END AS status;
```

**Cara membaca.** `status` = `pelengkap` (skor > 0 dan peringkat ≤ `limit`), `sudah kebutuhan kuat` (frekuensi pada peran ≥ ambang, jadi bukan pelengkap), atau `bukan pelengkap`. `karena` = kebutuhan kuat peran yang memicu rekomendasi.

**Contoh nyata — Data Analyst + JavaScript**

```
:params {role: 'Data Analyst', entity: 'JavaScript', min_frequency: 20, min_share: 0.05, min_weight: 3, limit: 10}
```

| entitas | peran | frekuensi_peran | skor | peringkat | karena | status |
| --- | --- | --- | --- | --- | --- | --- |
| JavaScript | Data Analyst | 3 | 373 | 2 | Analisis Data → Bahasa Inggris → Berpikir Analitis → Inisiatif dan Kemandirian → Kepemimpinan | pelengkap |

**Contoh nyata — Backend Developer + Laravel**

```
:params {role: 'Backend Developer', entity: 'Laravel', min_frequency: 26, min_share: 0.05, min_weight: 3, limit: 10}
```

| entitas | peran | frekuensi_peran | skor | peringkat | karena | status |
| --- | --- | --- | --- | --- | --- | --- |
| Laravel | Backend Developer | 61 | 0 | null | [] | sudah kebutuhan kuat |

## 6. Kueri gambar `graf_*` (untuk screenshot)

### 6.1 `graf_penjelasan_teknologi`

Gambar E1+E2: peran -> domain <- ISA* <- teknologi, ditambah relasi USES_TECH bila ada.

```cypher
MATCH (r:JobRole {name: $role})-[rd:REQUIRES_DOMAIN]->(d:Domain)
MATCH p = (t:Technology {name: $entity})-[:ISA*1..]->(d)
OPTIONAL MATCH u = (r)-[:USES_TECH]->(t)
RETURN r, rd, p, u;
```

Yang tampil: Simpul peran, domain peran, rantai ISA dari teknologi, dan relasi `USES_TECH` bila teknologi pernah disebut bersama peran. Tanpa `USES_TECH`, gambar ini memperlihatkan mengapa statusnya hanya kandidat. Uji pada **Backend Developer + Laravel**: 1 baris hasil.

### 6.2 `graf_penjelasan_skill`

Gambar E1+E3: peran -[REQUIRES_SKILL {frequency}]-> skill -[PART_OF]-> domain -[ISA*]-> akar.

```cypher
MATCH (r:JobRole {name: $role}), (s:Skill {name: $entity})
OPTIONAL MATCH q = (r)-[:REQUIRES_SKILL]->(s)
OPTIONAL MATCH p = (s)-[:PART_OF]->(:Domain)-[:ISA*0..]->(akar:Domain) WHERE NOT (akar)-[:ISA]->(:Domain)
RETURN r, s, q, p;
```

Yang tampil: Relasi `REQUIRES_SKILL` (klik untuk melihat `frequency`) dan rantai domain skill. Uji pada **QA Engineer + Pengujian Perangkat Lunak**: 1 baris hasil.

### 6.3 `graf_penjelasan_pelengkap`

Gambar E4: kebutuhan kuat peran yang memicu rekomendasi, dan bobot co-occurrence-nya.

```cypher
MATCH (r:JobRole {name: $role})-[q:REQUIRES_SKILL|USES_TECH]->(x)-[c:CO_OCCURS_WITH]-(y {name: $entity})
WHERE q.frequency >= $min_frequency AND c.weight >= $min_weight
RETURN r, q, x, c, y;
```

Yang tampil: Kebutuhan kuat peran yang memicu rekomendasi dan bobot `CO_OCCURS_WITH`-nya (klik relasi untuk melihat `weight`). Uji pada **Data Analyst + JavaScript**: 15 baris hasil.

## 7. Memastikan penjelasan sesuai dengan sistem

Setelah data diimpor ulang (misalnya sesudah kamus dibekukan), jalankan:

```powershell
.\.venv\Scripts\python.exe scripts\cek_kueri_penjelasan.py
```

Skrip ini memilih otomatis entitas untuk setiap peran (teknologi eksplisit, kandidat, dan tidak tersimpulkan; skill inti dan bukan inti; pelengkap dan bukan pelengkap), menjalankan kueri E1–E5 di Neo4j, lalu membandingkannya dengan `rsbp explain`. Hasil terakhir: **23 peran, 292 pasangan, 0 ketidakcocokan**. Kalau ada aturan yang diubah (misalnya ambang R3), skrip ini akan menunjukkan kueri penjelasan yang perlu ikut diubah.

## 8. Batasan

- **Kalimat lowongan asli tidak ada di Neo4j.** Database hanya memuat empat label sesuai skema proposal. Untuk justifikasi berupa kalimat, pakai `rsbp explain --role "<peran>" --entity <nama> --teks`.
- **Rincian metode penetapan peran** (judul / kalimat / domain dominan) juga hanya ada di `entry_predictions.csv`, dan ditampilkan oleh `rsbp explain`.
- **Hasil penjelasan tidak disimpan sebagai simpul atau relasi baru.** Inferensi dihitung saat kueri supaya kandidat tidak tercampur dengan bukti eksplisit, dan `rsbp integrity` akan menandai label di luar skema.

## 9. Masalah umum

| Gejala | Penyebab dan solusi |
| --- | --- |
| `Gagal mengakses Neo4j` di terminal | Docker belum jalan, kontainer mati, atau `$env:NEO4J_PASSWORD` belum diisi. Ulangi langkah 1.1 |
| Browser: *Expected parameter(s): role* | Parameter belum di-set. Jalankan `:params {...}` dulu (bagian 3) |
| Hasil kosong | Nama peran/entitas tidak persis sama (huruf besar-kecil), atau data belum diimpor. Cek dengan kueri di bagian 3 langkah 5 dan bagian 1.3 |
| Angka berbeda dengan laporan | Data diimpor dari versi kamus lain. Jalankan ulang langkah 1.2, lalu `scripts\cek_kueri_penjelasan.py` |
| Peringatan *CALL subquery without a variable scope clause* | Pakai versi berkas terbaru (`CALL (r) { ... }`) |

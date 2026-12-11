# Tutorial Bagian Agil dari Nol

**Pra-pemrosesan + Kamus Technology + Koordinator Evaluasi**

Tutorial ini membangun ulang bagianmu langkah demi langkah, mulai dari repo yang baru berisi
setup awal (audit CSV Mendeley) sampai skor precision/recall/F1. Di setiap langkah ada:
**tujuan → konsep → kode inti → cara mengecek → kesalahan umum**. Kode lengkapnya ada di
`src/rsbp/text.py`, `src/rsbp/preprocess.py`, dan `src/rsbp/evaluate.py`. Cuplikan di sini
hanya bagian yang penting untuk dipahami.

| Cara memakai tutorial | Perkiraan waktu |
| --- | --- |
| Mengikuti sambil membaca kode yang sudah jadi | 4–6 jam |
| Menulis ulang sendiri dari nol (disarankan untuk 1–2 modul) | 15–20 jam |

---

## Peta bagianmu dalam pipeline

```mermaid
flowchart LR
    R[7 berkas mentah] --> P[1. preprocess<br/>bersihkan, deduplikasi, saring]
    P --> E[entries.csv]
    E --> S[2. split evaluasi<br/>100 entri, seed 42]
    K[3. kamus Technology] --> X[ekstraksi - Pradipta]
    E --> X
    X --> PR[entry_predictions.csv]
    S --> A[4. anotasi manual A & B]
    A --> F[anotasi_final.csv]
    F --> SC[5. skor P/R/F1]
    PR --> SC
```

Bagianmu ada di **awal** pipeline (data dan kamus) dan di **akhir** (evaluasi). Karena itu
kualitas data dan kejujuran evaluasi seluruh proyek bergantung padamu.

---

## Langkah 0 — Persiapan (30 menit)

**Baca dulu** (wajib sebelum menulis kode):

1. Proposal bagian **1.5** (batasan), **3.1–3.3** (pra-pemrosesan dan ekstraksi), dan **3.8** (evaluasi).
2. `.agents/skills/rsbp-data/SKILL.md` dan `.agents/skills/rsbp-evaluation/SKILL.md`, yaitu
   aturan proyek untuk data dan evaluasi.
3. `docs/analysis/dataset-review.md`, berisi temuan awal tentang dataset.

**Siapkan environment:**

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock.txt
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\python.exe -m rsbp audit
```

**Cek:** `audit` harus menampilkan `"rows": 776`, `"inferred_posting_groups": 259`, dan
`"flagged_rows": 66`. Kalau angkanya berbeda, berkas Mendeley-mu tidak sama dengan versi 3.

> **Tiga aturan emas** (dari skill proyek):
> 1. **Raw tidak pernah ditimpa.** Semua hasil olahan ditulis ke `data/processed/`.
> 2. **Setiap hasil harus bisa ditelusuri ke sumbernya** (provenance).
> 3. **Split evaluasi dibuat sebelum kamus dituning**, dan split test tidak boleh diintip.

---

## Langkah 1 — Mengenal data (1–2 jam)

**Tujuan:** tahu bentuk setiap sumber sebelum memutuskan cara membersihkannya.

Lihat isi tiap berkas dengan pandas di Python interaktif:

```python
import pandas as pd
g = pd.read_csv("resource/glints_job_data_with_company2.csv", dtype=str, keep_default_na=False)
print(g.shape, list(g.columns))
print(g.skills.iloc[0])          # "['Sales Analysis', 'Data Analytics', ...]"
print(g.link.iloc[0])            # URL dengan ?utm_referrer=...&traceInfo=...
j = pd.read_csv("resource/job_list_with_description2.csv", dtype=str, keep_default_na=False)
print(j["Job Description"].iloc[0][:300])
w = pd.read_excel("resource/Dataset_Web Developer.xlsx", dtype=str)
print(w.Job_Adv.value_counts())  # Glints 1021, Jobstreet 781, Linkedin 618, Techinasia 229
```

**Temuan yang harus kamu catat** (semuanya memengaruhi desain langkah berikutnya):

| Sumber | Bentuk | Masalah | Keputusan |
| --- | --- | --- | --- |
| Mendeley | 1 baris = 1 kalimat | 66 baris berflag | Pertahankan flag, jangan buang |
| Glints (3 berkas) | Judul + daftar tag skill | Kolom `skills` berupa **literal list Python**; URL yang sama berbeda di query | Baca dengan `ast.literal_eval`; normalisasi URL |
| Jobstreet (2 berkas) | Judul + deskripsi panjang | Semua huruf kecil, bullet hilang, ada `&nbsp;` | Pecah jadi kalimat; bersihkan entitas HTML |
| Workbook Web Developer | 4 portal campur | Tanpa URL; ada artefak `PH P`, `React J S`; banyak judul non-IT | Dedup per baris; alias artefak di kamus; saring judul |

> **Kenapa tidak pakai `eval()` untuk kolom skills?** `eval` menjalankan kode apa pun yang
> tertulis di data. `ast.literal_eval` hanya menerima literal (list, string, angka), jadi data
> yang aneh akan ditolak, bukan dieksekusi.

---

## Langkah 2 — Normalisasi teks yang menjaga posisi (`text.py`, 2–3 jam)

### Masalah yang diselesaikan

Proposal meminta *case folding*, penghapusan spasi ganda, dan pembersihan karakter. Tapi kalau
teks diubah begitu saja, **posisi karakter bergeser**. Akibatnya, saat ekstraktor menemukan
"Laravel" di posisi 40–47 pada teks bersih, posisi itu tidak lagi menunjuk "Laravel" di teks
asli, dan evidence jadi tidak bisa ditelusuri.

**Solusinya: dua representasi.**

| Fungsi | Untuk apa | Panjang = teks asli? |
| --- | --- | --- |
| `match_view(text)` | Dicocokkan dengan kamus | **Ya**, sehingga posisinya langsung valid di teks asli |
| `clean_display(text)` | Ditampilkan dan dibaca manusia | Tidak (spasi ganda dihapus) |
| `dedup_key(text)` | Mendeteksi duplikat | Tidak |

### Kode inti

```python
def match_view(text: str) -> str:
    """Casefold per karakter dengan panjang tetap; dipakai hanya untuk pencocokan."""
    text = _decode_entities_same_length(text)   # "&nbsp;" (6 char) -> " " + 5 spasi
    out = []
    for ch in text:
        if ch in _SPACE_LIKE:                    # NBSP, zero-width, tab, newline -> spasi
            out.append(" ")
            continue
        ch = _SAME_LENGTH_PUNCT.get(ch, ch)      # kutip miring -> ', strip panjang -> -
        low = ch.lower()
        out.append(low if len(low) == 1 else ch) # "İ".lower() jadi 2 char -> pakai aslinya
    view = "".join(out)
    assert len(view) == len(text)
    return view
```

Perhatikan trik di baris terakhir loop. Ada huruf Unicode yang berubah panjang ketika dijadikan
huruf kecil. Kalau dibiarkan, posisi akan bergeser, jadi huruf seperti itu dibiarkan apa adanya.

### Memecah deskripsi menjadi kalimat

`split_sentences` **tidak mengubah teks**. Ia hanya mengembalikan daftar posisi `(start, end)`.
Batas kalimatnya adalah tanda akhir kalimat yang **diikuti spasi**, titik koma, bullet, atau
baris baru. Karena syarat "diikuti spasi" itu, `Node.js` dan `.NET` aman: titiknya tidak
diikuti spasi. Singkatan seperti `e.g.` dan `dll.` dikecualikan lewat daftar `_ABBREVIATIONS`.

```python
>>> text = "Experience with Node.js and .NET Core. Know C++, e.g. STL; Strong SQL"
>>> [text[s:e] for s, e in split_sentences(text)]
['Experience with Node.js and .NET Core.', 'Know C++, e.g. STL;', 'Strong SQL']
```

### Cek

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_text_preprocess -v
```

**Kesalahan umum:** memakai `text.lower()` lalu mengambil posisi dari teks hasil itu untuk
evidence. Ini benar untuk 99% teks, lalu diam-diam salah di sisanya.

---

## Langkah 3 — Membaca 7 sumber menjadi satu bentuk (`preprocess.py`, 2 jam)

**Konsep:** semua sumber diubah ke satu struktur yang sama, `Posting`, supaya langkah-langkah
berikutnya tidak perlu tahu asal datanya.

```python
@dataclass
class Posting:
    doc_id: str          # MEN-<sent_id>, GLI-<uuid8>, JST-<nomor>, WEB-<baris>
    source: str          # mendeley / glints / jobstreet / webdev_<portal>
    source_file: str
    row_number: int      # baris di berkas mentah -> provenance
    title: str
    company: str
    url_key: str         # URL tanpa query/fragment
    unit: str            # "sentence" atau "skill_tags"
    raw_text: str        # teks mentah persis
    flag: str = ""
    in_scope: bool = True
    scope_reason: str = ""
    duplicate_of: str = ""
```

Ada satu loader per sumber: `load_primary`, `load_glints`, `load_jobstreet`, dan `load_webdev`.
Bagian terpenting di sini adalah **unit**. Deskripsi (Jobstreet, workbook-Jobstreet) dipecah jadi
kalimat, sedangkan daftar tag (Glints, LinkedIn, Techinasia) tetap satu entri karena tidak
punya kalimat.

---

## Langkah 4 — Deduplikasi bertingkat (1 jam)

```python
def url_key(url: str) -> str:
    parts = urlsplit(url.strip())
    return f"{parts.netloc.lower()}{parts.path.rstrip('/')}"
```

Lowongan yang sama muncul dengan `?traceInfo=` berbeda, sehingga query harus dibuang dulu
sebelum URL dibandingkan. Urutan aturannya:

1. **URL sama** (Glints, Jobstreet) → duplikat.
2. **Baris identik** (workbook tidak punya URL): portal + judul + teks.
3. **Deskripsi identik dengan panjang ≥ 200 karakter** → duplikat (lowongan yang diposting ulang).
   Batas 200 karakter penting: daftar tag pendek seperti "frontend javascript" bisa sama
   persis untuk dua lowongan yang berbeda, jadi tidak boleh dianggap duplikat.
4. Di dalam satu lowongan, kalimat identik disimpan sekali.

**Cek:** `reports/preprocess/summary.json` → `duplicates_dropped`. Glints 104 (URL), Jobstreet
69 (URL) + 35 (deskripsi), workbook 321 (baris) + 21 (deskripsi).

---

## Langkah 5 — Menyaring lowongan non-IT (1–2 jam, banyak menimbang)

Pencarian di portal ikut menjaring lowongan graphic designer, digital marketing, dan sejenisnya.
Aturannya **berlapis dua**:

```python
hard = HARD_OUT_OF_SCOPE_TITLE.search(title)   # footwear, kurir, drafter, HSE, ...
if hard:                       -> keluarkan (tidak bisa diselamatkan kata IT)
match = OUT_OF_SCOPE_TITLE.search(title)       # graphic, marketing, data entry, admin, ...
keep  = IT_TITLE.search(title)                 # analyst, developer, engineer, programmer, ...
if match and not keep:         -> keluarkan
elif match:                    -> pertahankan, catat alasannya
```

| Judul | Hasil | Karena |
| --- | --- | --- |
| Graphic Designer | keluar | `graphic`, tanpa kata IT |
| Sales **Data Analyst** | masuk | `analyst` menang atas `sales` |
| **Salesforce Developer** | masuk | `salesforce` ada di whitelist |
| Footwear **Developer** Staff | keluar | pengecualian keras |
| Data Warehouse Engineer | masuk | "warehouse" sengaja tidak dipakai sebagai pola |

**Cara meninjau (dua arah!):**

1. Lowongan yang **dikeluarkan**: buka `data/processed/postings.csv`, filter `in_scope = 0`,
   kelompokkan per `scope_reason`, lalu baca judulnya. Apakah ada lowongan IT yang ikut terbuang?
2. Lowongan yang **lolos** tetapi judulnya tidak cocok dengan peran mana pun. Dari sinilah
   ditemukan 26 lowongan non-IT yang bocor (kurir, footwear, staff finance).

Setiap keputusan dicatat di `scope_reason`, jadi tidak ada data yang hilang diam-diam.

---

## Langkah 6 — Membuat entri dan keluaran (1 jam)

`build_entries` memecah setiap lowongan menjadi entri dan menyimpan **posisinya di teks mentah**:

```python
for index, (start, end) in enumerate(spans, start=1):
    piece = text[start:end]
    entries.append({"entry_id": f"{posting.doc_id}-S{index:02d}", "raw_start": start,
                    "raw_end": end, "text": piece, "text_clean": clean_display(piece), ...})
```

Untuk Mendeley, `doc_id` entri diganti menjadi kelompok posting penerbit (`MENP-…`). Ini
dipakai nanti agar satu kelompok tidak terpecah ke split dev dan test.

```powershell
.\.venv\Scripts\python.exe -m rsbp preprocess
```

**Cek:** `entries_in_scope` = **9.710** (776 primer + 8.934 tambahan), lalu jalankan:

```python
import csv
rows = list(csv.DictReader(open("data/processed/entries.csv", encoding="utf-8")))
r = rows[1000]; print(r["text"], r["raw_start"], r["raw_end"])   # text == raw[raw_start:raw_end]
```

---

## Langkah 7 — Kamus Technology (3–5 jam, paling banyak berpikir)

### Format `resource/dictionaries/technology.csv`

```text
name,category,aliases,short_aliases
Laravel,Backend Framework,laravel;lavarel;laravell,
Kotlin,Programming Language|Mobile Development,kotlin,
Go,Programming Language,golang;go lang;go-lang,go
```

| Kolom | Isi |
| --- | --- |
| `name` | Nama baku: satu entitas, satu nama |
| `category` | Domain induk (relasi `ISA`), harus ada di `domain.csv`. Boleh 2, dipisah `\|` |
| `aliases` | Variasi penulisan, dipisah `;`. Dicocokkan tanpa membedakan huruf besar/kecil |
| `short_aliases` | Alias pendek ambigu (Go, R, C). Hanya diterima sebagai item daftar bahasa pemrograman |

### Aturan isi kamus

1. **Technology = alat/bahasa/framework yang disebut namanya.** Konsep seperti "Databases",
   "NoSQL", "MVC", atau "DevOps" masuk Skill (bagian Andie), bukan Technology.
2. **Alias generik tidak boleh**, karena "spreadsheet" bisa berarti Excel atau Google Sheets.
3. **Hati-hati kata yang punya arti lain:** `excel in`, `react to`, `swift response`. Ekstraktor
   menolak kasus seperti ini lewat `NEGATIVE_FOLLOW` (bagian Pradipta).
4. **Artefak scraping ditulis apa adanya sebagai alias:** `ph p`, `react j s`, `jav a`.

### Cara memperluas kamus (sesuai proposal 3.3)

```powershell
.\.venv\Scripts\python.exe -m rsbp extract                 # butuh modul Pradipta
.\.venv\Scripts\python.exe scripts\review_kamus.py         # kandidat dari tag, TANPA split test
```

Hasilnya ada di `reports/review/`:

- `kandidat_tag_tak_terpetakan.csv`: tag Glints/LinkedIn yang tidak cocok dengan alias mana pun.
  Ini sumber kandidat paling bersih karena tag sudah berupa nama baku.
- `konteks_alias_ambigu.csv`: 6 contoh konteks per alias rawan, untuk dinilai benar atau salah.

Setelah mengubah kamus, **selalu** jalankan:

```powershell
.\.venv\Scripts\python.exe -m rsbp check-taxonomy   # 0 siklus, 0 alias bentrok
```

Ukur dampaknya dengan membandingkan `reports/extraction/summary.json` sebelum dan sesudah.
Contoh yang tercatat: Technology 9.148 → 9.511 penyebutan, dan entri tanpa entitas
32,72% → 32,43%.

---

## Langkah 8 — Split evaluasi (1 jam, sekali seumur proyek)

### Desain dan alasannya

| Keputusan | Alasan |
| --- | --- |
| 100 entri, `seed=42` | Ukuran rancangan awal; seed membuat hasil bisa diulang |
| 50 primer + 50 tambahan | Kalau proporsional, Mendeley hanya kebagian ±8 entri |
| **Satu entri per kelompok lowongan** | Kalimat-kalimat dari lowongan yang sama mirip. Kalau ada di dev dan test sekaligus, skor test jadi terlalu bagus (bocor) |
| 60 dev / 40 test | Dev untuk memperbaiki aturan, test untuk skor yang dilaporkan |
| Dibuat **sebelum** tuning kamus | Kalau kamus dituning sambil melihat entri test, skornya tidak jujur |

```python
for corpus, quota in (("primer", 50), ("tambahan", 50)):
    groups = sorted(kelompok_corpus_ini)
    rng.shuffle(groups)
    picked = [rng.choice(entri_kelompok[g]) for g in groups[:quota]]   # 1 entri / kelompok
    # 60% pertama -> dev, sisanya -> test
```

```powershell
.\.venv\Scripts\python.exe -m rsbp eval-split   # menolak jalan kalau split.csv sudah ada
```

Keluarannya: `split.csv`, `anotasi_template.csv` (tanpa prediksi sistem, supaya anotator
tidak terpengaruh), dan `kasus_sulit_template.csv` (40 kasus yang dilaporkan terpisah).

---

## Langkah 9 — Anotasi manual (koordinasi)

1. Salin template menjadi `anotasi_A.csv` (Andie) dan `anotasi_B.csv` (Maulana). Mereka
   mengerjakan **sendiri-sendiri** sesuai `docs/evaluasi/pedoman-anotasi.md`.
2. Anotator mengirim berkasnya kepadamu, lalu **kamu** yang mengeceknya. Perintah ini hanya ada
   di foldermu, tidak ada di zip anggota lain:
   ```powershell
   .\.venv\Scripts\python.exe -m rsbp eval-validate --file data\annotation\anotasi_A.csv
   ```
   Validator mencari nama yang tidak ada di kamus dan memberi saran (`Lavarel` → `Laravel`).
   Kalau typo lolos, satu salah ketik dihitung sebagai FN palsu.
3. Ukur kesepakatan **sebelum** berdiskusi:
   ```powershell
   .\.venv\Scripts\python.exe -m rsbp eval-agreement
   ```
4. Buat draf final. Baris yang sepakat terisi otomatis, sedangkan yang berbeda ditandai `DISKUSI`:
   ```powershell
   .\.venv\Scripts\python.exe -m rsbp eval-adjudicate
   ```
5. Rapat adjudikasi → simpan sebagai `anotasi_final.csv` → validasi lagi.

> **Kenapa harus dua anotator?** Kesepakatan antar-anotator menunjukkan seberapa jelas tugas
> pelabelannya. Kalau dua manusia saja hanya sepakat 70%, wajar kalau sistem rule-based juga
> tidak sempurna, dan angka itu menjadi pembanding yang adil di laporan.

---

## Langkah 10 — Precision, recall, F1 (1 jam)

Untuk setiap entri, bandingkan **himpunan nama baku** label emas (G) dengan prediksi sistem (P):

- **TP** = |G ∩ P| (benar ditemukan), **FP** = |P − G| (salah tangkap), **FN** = |G − P| (terlewat)
- Precision = TP / (TP + FP), Recall = TP / (TP + FN), F1 = 2PR / (P + R)
- **Micro-average:** jumlahkan TP, FP, dan FN dari Technology dan Skill dulu, baru hitung rumusnya.

**Contoh hitung manual** (bagian Technology dari tes `test_micro_precision_recall_f1`):

| Entri | Emas | Sistem | TP | FP | FN |
| --- | --- | --- | ---: | ---: | ---: |
| E1 | {Java} | {Java, JavaScript} | 1 | 1 | 0 |
| E2 | {JavaScript, React} | {JavaScript} | 1 | 0 | 1 |
| **Total** | | | **2** | **1** | **1** |

Precision = 2/3 = 0,667, Recall = 2/3 = 0,667, F1 = 0,667.

**Denominator nol:** kalau tidak ada positif sama sekali (TP + FP = 0), precision dicatat sebagai
`None`, bukan 0 dan bukan 1. Laporkan apa adanya.

```powershell
.\.venv\Scripts\python.exe -m rsbp eval-score --gold data\annotation\anotasi_final.csv
```

Laporkan skor **split test**. Daftar setiap FP/FN ada di `reports/evaluation/errors.csv` dan
diserahkan ke Pradipta untuk analisis galat.

---

## Langkah 11 — Tes unit (1–2 jam)

Tes tidak dibuat untuk semua hal, tapi untuk hal yang **mudah rusak diam-diam**:

| Tes | Yang dijaga |
| --- | --- |
| `test_match_view_keeps_length_and_folds` | Panjang tetap → posisi evidence valid |
| `test_split_keeps_technology_punctuation_and_abbreviations` | `Node.js`, `.NET`, `e.g.` tidak memecah kalimat |
| `test_skill_list_is_parsed_without_eval` | Data berbahaya ditolak, bukan dieksekusi |
| `test_duplicates_by_url_and_description_are_marked` | Aturan dedup bertingkat |
| `test_scope_review_rules` | Keputusan cakupan (termasuk yang **tidak boleh** ikut terbuang) |
| `test_entries_are_exact_raw_substrings` | `text == raw[raw_start:raw_end]` |
| `test_split_is_grouped_seeded_and_not_overwritten` | Tidak ada kebocoran kelompok, hasil bisa diulang, split tidak tertimpa |
| `test_micro_precision_recall_f1` | Rumus skor |

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

---

## Langkah 12 — Urutan menjalankan semuanya

```powershell
.\.venv\Scripts\python.exe -m rsbp audit
.\.venv\Scripts\python.exe -m rsbp preprocess
.\.venv\Scripts\python.exe -m rsbp check-taxonomy
.\.venv\Scripts\python.exe -m rsbp extract
.\.venv\Scripts\python.exe scripts\review_kamus.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

`eval-split` hanya dijalankan **sekali**. Split di proyek ini sudah dibuat, jadi jangan
dijalankan lagi.

---

## Kesalahan umum

| Kesalahan | Akibat | Pencegahan |
| --- | --- | --- |
| Mengubah kamus sambil melihat entri split test | Skor test terlalu bagus, tidak jujur | `review_kamus.py` sudah membuang entri test |
| Menjalankan `eval-split --force` setelah anotasi dimulai | Anotasi tidak cocok lagi dengan split | Jangan pakai `--force` |
| Mengisi label emas dengan prediksi sistem | Skor jadi 100% palsu | Template sengaja tidak memuat prediksi |
| Menganggap kalimat tanpa entitas = kegagalan | Salah menyimpulkan | Isinya banyak berupa syarat pendidikan atau profil perusahaan |
| Menyebut frekuensi sebagai "jumlah lowongan" | Klaim salah | Unitnya **entri** (kalimat/daftar tag) |
| Teks Indonesia rusak di terminal Windows | `UnicodeEncodeError` | `$env:PYTHONIOENCODING='utf-8'` |

---

## Latihan untuk menguji pemahaman

1. Ubah `MIN_POSTING_TEXT_FOR_TEXT_DEDUP` dari 200 menjadi 50, lalu jalankan `preprocess`.
   Sumber mana yang paling banyak kehilangan lowongan, dan kenapa itu salah?
2. Tambahkan judul "Data Analyst Fashion Retail" ke `test_scope_review_rules`. Tebak dulu
   hasilnya, baru jalankan tesnya.
3. Hitung manual P/R/F1 untuk: emas {Python, SQL, Tableau} dan sistem {Python, SQL, Excel}.
4. Kenapa `split_sentences` tidak memecah `"Node.js developer"` tetapi memecah `"Node.js. Developer"`?
5. Kalau kamu menambah alias `net` (tanpa titik) untuk .NET, kalimat apa yang akan salah tangkap?

<details><summary>Kunci jawaban</summary>

1. Sumber berupa daftar tag: Glints (+7 lowongan terbuang, +2 lagi di workbook-Glints) dan
   LinkedIn (+7), sementara Jobstreet hampir tidak berubah. Dua lowongan berbeda bisa saja punya
   tag yang sama persis ("SQL, Python, Excel"), lalu salah dihapus sebagai duplikat. Deskripsi
   panjang yang identik jauh lebih mungkin merupakan lowongan yang sama yang diposting ulang.
2. Masuk cakupan: `analyst` ada di whitelist IT dan "fashion" bukan pengecualian keras.
3. TP = 2, FP = 1, FN = 1 → P = R = F1 = 0,667.
4. Batas kalimat butuh tanda baca yang **diikuti spasi**. Di "Node.js developer", titiknya
   diikuti "j". Di "Node.js. Developer", titik kedua diikuti spasi.
5. "net income", "net-zero", "gross and net salary", dan sejenisnya.

</details>

---

## Persiapan pertanyaan dosen

**"Proposal bilang hanya Mendeley. Kenapa ada data portal?"**
Atas keputusan kelompok, korpus tambahan dipakai untuk memperkaya jaringan. Mendeley tetap
korpus primer, dan semua hasil juga dilaporkan untuk korpus primer saja. Konsekuensinya,
batasan 1.5.1 berubah dan hal ini dinyatakan di laporan.

**"Bagaimana kamu tahu hasil ekstraksi benar?"**
Dengan 100 entri berlabel manual dari dua anotator independen. Split test (40 entri) dibuat
dan dibekukan sebelum kamus dituning, dan tidak pernah dilihat saat tuning.

**"Kenapa case folding tidak langsung diterapkan ke teks?"**
Karena posisi karakter akan bergeser dan evidence tidak bisa ditelusuri ke teks asli.
Representasi pencocokan sengaja dibuat sama panjang dengan teks asli.

**"Bagaimana kamu menangani duplikat?"**
Tiga tingkat: URL tanpa query, baris identik, dan deskripsi identik minimal 200 karakter.
Semua dihitung dan dilaporkan per sumber.

**"Apa bedanya Technology dan Skill?"**
Technology adalah alat/bahasa/framework yang disebut namanya (Laravel, PostgreSQL). Skill adalah
kemampuan (perancangan API, manajemen basis data). Validator menolak nama yang sama dipakai
di kedua label.

---

## Daftar berkas milikmu

| Berkas | Isi |
| --- | --- |
| `src/rsbp/text.py` | `match_view`, `clean_display`, `dedup_key`, `split_sentences` |
| `src/rsbp/preprocess.py` | Loader 7 sumber, dedup, cakupan, entri, ringkasan |
| `src/rsbp/evaluate.py` | Split, skor, kesepakatan, validasi anotasi, adjudikasi |
| `resource/dictionaries/technology.csv` | 287 teknologi |
| `scripts/review_kamus.py`, `scripts/perubahan_kamus_technology.py` | Tinjauan dan perubahan kamus |
| `data/annotation/*` | Split, template, anotasi A/B |
| `docs/review/tinjauan-minggu-1.md` | Keputusan Minggu 1 |
| `docs/laporan/bab-praproses-evaluasi.md` | Draf bab laporan |
| `docs/evaluasi/runbook-minggu-2.md` | Langkah Minggu 2 |

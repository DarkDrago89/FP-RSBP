# Pedoman anotasi manual (evaluasi ekstraksi)

Koordinator: Agil. Anotator usulan: Andie (A) dan Maulana (B) — tidak menulis aturan ekstraksi.

## Berkas

1. Salin `data/annotation/anotasi_template.csv` menjadi `anotasi_A.csv` (Andie) dan
   `anotasi_B.csv` (Maulana). Jangan saling melihat isi sebelum selesai.
2. Isi tiga kolom untuk **setiap** dari 100 baris; pisahkan beberapa label dengan `;`.
3. Jangan membuka `data/processed/entry_predictions.csv` atau `evidence.csv` saat menganotasi
   (mencegah terjangkar pada prediksi sistem).

## Kolom

| Kolom | Isi | Contoh |
| --- | --- | --- |
| `gold_technology` | Nama baku Technology yang **disebut** di teks | `Laravel;MySQL` |
| `gold_skill` | Nama baku Skill yang dinyatakan teks | `Perancangan API;Manajemen Basis Data` |
| `gold_role` | Peran hanya bila **eksplisit** di judul (`title`) atau teks; selain itu `Unknown` | `Backend Developer` |
| `catatan` | Keraguan, entitas yang tidak ada di kamus (tulis `BARU: nama`) | `BARU: Kotlin Multiplatform` |

## Aturan

- Pakai **nama baku** dari `resource/dictionaries/technology.csv`, `skill.csv`, `jobrole.csv`
  (kolom `name`). Alias/salah eja ditulis sebagai nama bakunya (`Lavarel` → `Laravel`).
- Label setiap entitas **sekali** per entri walau disebut berulang.
- Jangan menyimpulkan: "pengalaman backend" tidak berarti `Laravel`; peran tidak ditebak dari
  skill. Teknologi yang hanya tersirat dari domain **tidak** dilabeli.
- Entitas yang benar tetapi tidak ada di kamus: tulis di `catatan` sebagai `BARU: …`; jangan
  dimasukkan ke kolom label (agar dapat dihitung terpisah sebagai celah kamus).
- Baris tanpa entitas: biarkan kolom Technology/Skill kosong, `gold_role` = `Unknown`.

## Setelah selesai

Anotator mengirim berkasnya ke koordinator (Agil). Koordinator mengecek setiap berkas di
foldernya (harus `"ok": true`; typo nama baku diberi saran nama yang benar):

```powershell
.\.venv\Scripts\python.exe -m rsbp eval-validate --file data\annotation\anotasi_A.csv
```

Setelah kedua berkas valid, koordinator menjalankan:

```powershell
.\.venv\Scripts\python.exe -m rsbp eval-agreement --a data\annotation\anotasi_A.csv --b data\annotation\anotasi_B.csv
```

Diskusikan setiap baris di `disagreements`, sepakati label, simpan sebagai
`data/annotation/anotasi_final.csv` (kolom sama), lalu:

```powershell
.\.venv\Scripts\python.exe -m rsbp eval-score --gold data\annotation\anotasi_final.csv
```

Laporkan skor split `test` sebagai hasil; split `dev` hanya untuk memperbaiki aturan.
`kasus_sulit_template.csv` (40 entri) boleh dianotasi dengan cara sama dan dilaporkan terpisah.

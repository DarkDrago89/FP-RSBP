# 13 — Folder kerja Andie dan Maulana (11 Des 2026)

Atas permintaan Agil, bagian Andie dan Maulana dikerjakan di folder terpisah, sama seperti bagian Agil.

| Folder | Asal | Isi awal |
| --- | --- | --- |
| `..\FP-Andie` | `2-Andie-KamusSkill-Domain-Taksonomi.zip` | 30 berkas |
| `..\FP-Maulana` | `5-Maulana-Analisis-Jaringan.zip` | 55 berkas |

Kedua folder tidak punya venv sendiri. Perintah dijalankan dengan Python dari `..\FP-RSBP\.venv`
dan `PYTHONPATH` diarahkan ke `src` folder masing-masing, sehingga kode yang dipakai adalah kode di
folder itu (dicek lewat `rsbp.__file__`). Tes awal di kedua folder lulus.

**Batasan.** Ada tugas yang tidak dikerjakan karena wajib dilakukan manusia:
- Anotator A (Andie) dan anotator B (Maulana): label emas harus berasal dari dua manusia yang
  independen. Agil sendiri juga tidak bisa menjadi anotator karena ikut menulis aturan ekstraksi.
- Ikut rapat adjudikasi.
- Telaah kewajaran oleh pihak berlatar TI. Instrumennya disiapkan (perlakuan 19), tetapi
  penilaiannya tidak diisi.

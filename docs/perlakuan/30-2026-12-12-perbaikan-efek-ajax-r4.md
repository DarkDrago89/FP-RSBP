# 30 — Perbaikan efek AJAX pada R4 Skill pelengkap (12 Des 2026)

**Permintaan.** "perbaiki", jawaban atas pertanyaan apakah efek AJAX di R4 diperbaiki sekarang atau
dibiarkan sebagai batasan.

## Masalah

Dengan skor jumlah lift (perlakuan 29), AJAX menjadi pelengkap nomor satu untuk Backend, Frontend,
Full Stack, dan Web Developer, dan masuk lima besar di 8 dari 23 peran. Ada dua sebab:

- **Lift sebanding dengan `1/f_y`.** AJAX hanya muncul di 21 entri.
- **Entri yang sama terhitung berkali-kali.** 21 entri itu kebanyakan daftar tag panjang, sehingga
  terhitung untuk 19 dari 37 pemicu Backend Developer. Total bobotnya 151 dari 21 entri.

## Yang dikerjakan

| Langkah | Hasil |
| --- | --- |
| Diagnosis | Rincian pemicu AJAX vs MongoDB per peran, dengan lift per pasangan |
| Banding 8 cara penilaian pada 23 peran | Diukur dengan dua angka: jumlah hub di lima besar, dan jumlah peran yang memasukkan AJAX ke lima besar. Hasilnya ada di `docs/review/tinjauan-aturan-inferensi.md`. Opsi yang ditolak: leverage dan `w·ln(lift)` (hub kembali), rata-rata lift (entitas sangat langka naik), *smoothing* `f_y+50` (konstanta harus disetel), dan NPMI semua pemicu (memihak dukungan luas; Objective-C turun ke #30 untuk Mobile Developer) |
| Aturan baru | Skor = **jumlah NPMI lima pemicu terkuat**, dengan `NPMI = ln(lift)/ln(N/w)`. Lima adalah jumlah alasan yang memang sudah ditampilkan di kolom `karena`, jadi skor = jumlah nilai alasan yang ditampilkan |
| Kode | `src/rsbp/inference.py` (`npmi`, `TOP_TRIGGERS`), `cypher/10-inferensi.cypher` (`complementary`), `cypher/50-penjelasan.cypher` (`jelaskan_pelengkap`; `graf_penjelasan_pelengkap` kini hanya menggambar lima pemicu itu), `src/rsbp/explain.py` (teks "jumlah NPMI") |
| Tes | 3 tes baru: model efek AJAX, skor hanya dari pemicu terkuat, batas NPMI. Tes hub diganti ke NPMI. Total 74 tes lolos |
| Gambar | Label simpul pada gambar jalur diberi jarak dalam poin. Sebelumnya, pada gambar pendek, label menutupi separuh simpul |
| Dokumen dibangkitkan ulang | `docs/laporan/irisan/*.md`, gambar `docs/laporan/gambar/irisan/`, `docs/laporan/bab-irisan-*.md`, `docs/panduan/kueri-penjelasan-neo4j.md`, `docs/panduan/penjelasan-rsbp-explain.md`. Catatan manual di `scripts/kerja_irisan.py` ditinjau ulang terhadap hasil baru |

## Verifikasi

| Pemeriksaan | Hasil |
| --- | --- |
| Tes unit | 74/74 |
| Kueri uji offline / Neo4j | 113/113 / 113/113; `mismatch_vs_offline` kosong |
| Neo4j vs cermin Python, ketat (skor, urutan, alasan, jumlah pemicu) | 1150 baris, 0 beda |
| `scripts/cek_kueri_penjelasan.py` | 23 peran, 289 pasangan, 362 kueri graf, 0 beda |
| Data dan graf | Tidak berubah (versi impor tetap `75bd87253a232b1d`); yang berubah hanya kueri aturan |

## Dampak

- **AJAX.** Tidak lagi nomor satu di peran mana pun. Peringkatnya kini Frontend #2, Web #3, Full
  Stack #4, Software Engineer #4, dan Backend #8.
- **Pelengkap yang khas peran kembali.** Objective-C #1 untuk Mobile Developer, Hibernate #3 untuk
  Backend Developer. Business Analyst kini mendapat Arsitektur Perangkat Lunak, Statistika, dan
  Microsoft Excel (sebelumnya Jira, Odoo, Jenkins).
- **Batasan yang tersisa.** Co-occurrence tetap global, jadi IT Support Specialist dan UI/UX Designer
  masih mendapat pelengkap web. Peran kecil seperti Database Administrator tetap rapuh.

## Tidak dikerjakan

- **Word `Contoh-Hasil-Explain-FP-RSBP.docx` tidak diperbarui.** Sesuai permintaan, keluaran dibuat
  dalam Markdown saja. Tiga dari enam contoh di Word kini berbeda di bagian R4. Panduan Markdown
  menyebut hal ini.
- **Kueri uji tidak ditambah atau diubah.** Penilaian relevansi pelengkap baru adalah tugas manusia
  (lembar kewajaran).

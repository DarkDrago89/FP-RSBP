# 24 — Dokumen Word contoh hasil explain, dan uji penjelasan di Neo4j (11 Des 2026)

**Dokumen.** `RSBP\Contoh-Hasil-Explain-FP-RSBP.docx` (8 halaman). Satu contoh per irisan anggota,
masing-masing berisi tabel aturan ✓/✗ beserta penjelasannya dan kalimat lowongan asli sebagai
justifikasi (penyebutan ditebalkan):

| Anggota | Contoh | Jenis |
| --- | --- | --- |
| Agil | Data Analyst (ringkasan) | Ringkasan kebutuhan peran |
| Agil | Data Analyst + Debugging | Kesimpulan negatif |
| Andie | Backend Developer + Laravel | Teknologi eksplisit dengan rantai ISA |
| Pradipta | Data Engineer + SQL | Teknologi eksplisit |
| Hisyam | Cloud Engineer + Git | Teknologi kandidat (bukan kebutuhan pasti) |
| Maulana | QA Engineer + Pengujian Perangkat Lunak | Skill inti terhadap ambang |

Contoh dipilih otomatis dari data (teknologi eksplisit teratas, kandidat pertama, skill inti
teratas), bukan dikarang. Dokumen dicek dengan dibuka di Word dan halamannya dirender.

**Pertanyaan: apakah penjelasan bisa dimasukkan ke Neo4j?** Diuji langsung di database:
- **Bagian penalaran: bisa.** Kueri Cypher memberi angka yang identik dengan `rsbp explain`:
  Backend Developer + Laravel (jalur Laravel → Backend Framework → Backend, eksplisit, 61), Cloud
  Engineer + Git (Git → Version Control → DevOps, kandidat), QA Engineer + Pengujian Perangkat Lunak
  (19 dari 51 entri).
- **Kalimat lowongan asli: tidak ada di Neo4j.** Database hanya berisi 4 label sesuai skema
  proposal. Kalimat dan span ada di `evidence.csv`.
- **Hasil penjelasan sebaiknya tidak disimpan sebagai simpul atau relasi baru**, karena desain
  menghitung inferensi saat kueri supaya kandidat tidak tercampur dengan bukti, dan cek keutuhan
  akan menandai label di luar skema. Opsi bila tetap diinginkan: label terpisah `:Evidence`, dengan
  skema dan cek keutuhan diperbarui.

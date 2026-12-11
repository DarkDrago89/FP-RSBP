# 22 — Commit per fitur dan pemetaan ke lima aktivitas rekayasa pengetahuan (11 Des 2026)

## A. Commit per fitur (atas persetujuan Agil)

Cabang baru `integrasi-pipeline-v2` dari `main` di repo `FP-RSBP`, berisi 10 commit:

| Commit | Isi |
| --- | --- |
| `257d6f9` chore(deps) | matplotlib |
| `f6dca9a` data | 3 korpus portal tambahan + dokumentasi dataset |
| `7c118f3` feat(preprocess) | normalisasi, dedup bertingkat, filter cakupan dua lapis |
| `80078b4` feat(kamus) | kamus Domain/Skill/Technology/JobRole, validator taksonomi, skrip perubahan kamus |
| `a9056d2` feat(extract) | ekstraksi entitas, JobRole, co-occurrence, `edges.csv` deterministik |
| `4fb0ab5` feat(neo4j) | impor idempoten, cek keutuhan, 4 aturan inferensi, kueri uji |
| `733d122` feat(network) | centrality, Louvain, gambar, skrip visualisasi Neo4j |
| `4e2879a` feat(evaluasi) | split beku, anotasi silang, validasi, adjudikasi, skor |
| `3097a8f` feat(cli) | perintah per tahap, `run_pipeline.ps1`, pembuat paket |
| `a1f419a` docs | pembagian v2, checklist anggota, draf bab, log perlakuan |

**Verifikasi.** Tidak ada berkas rahasia (`.env` di-ignore), total ±1,3 MB. Checkout baru cabang
ini (worktree detached terpisah) lulus semua tes, dan `preprocess`, `check-taxonomy`, `extract`
memberi angka yang sama (9.710 entri, 287 teknologi, 89 skill, 31,47% tanpa entitas). **Belum
di-push.** Push dilakukan Agil sendiri:

```powershell
git push -u origin integrasi-pipeline-v2
```

Catatan lisensi: data portal (Glints, Jobstreet, workbook) ikut di-commit. Bila repo GitHub
publik, periksa dulu izin redistribusinya (lihat `docs/analysis/dataset-review.md`).

## B. Pemetaan tugas ke lima aktivitas (slide dosen)

Dosen menunjukkan lima aktivitas rekayasa pengetahuan: *knowledge acquisition, knowledge
validation, knowledge representation, inferencing, explanation and justification*. Setiap
anggota harus berkontribusi di setiap aktivitas. Tahap pada pembagian v2 dipetakan ulang:

| Aktivitas | Tugas setiap anggota |
| --- | --- |
| Knowledge acquisition | Tinjau 30 evidence peran irisan; usulan kamus domain milik |
| Knowledge representation | Definisi peran dan subpohon domain; **aturan milik dikodekan** |
| Knowledge validation | Kueri uji per peran (2 positif + 1 negatif); anotasi silang 40 entri; analisis galat |
| Inferencing | Semua aturan untuk peran irisan, dan aturan milik untuk semua peran |
| Explanation & justification | Minimal 3 kesimpulan per peran dengan jalur penalaran dan 2 kalimat bukti asli; gambar Neo4j jalur kesimpulan |
| Laporan | Subbab irisan dan subbab aturan milik |

Berkas diperbarui: `docs/pembagian-tugas.md` (repo, FP, FP-Andie, FP-Maulana, identik),
`docs/tugas/1–5`, dan `RSBP\Pembagian-Tugas-FP-RSBP-v2.docx` (9 halaman, dengan tabel arti kelima
aktivitas). Jadwal dan tenggat (akhir Senin 14 Des) tidak berubah. Perubahan dokumen ini **belum
di-commit**.

**Celah yang ditemukan.** Slide menyebut explanation and justification sebagai *program tambahan* yang
menjawab pertanyaan pengguna dan menunjukkan bagaimana kesimpulan dicapai. Sistem saat ini sudah
menyimpan bahan penjelasan (jalur `ISA*`, status eksplisit/kandidat, frekuensi, kalimat bukti
dengan span), tetapi belum punya satu perintah yang merangkainya menjadi penjelasan untuk satu
pertanyaan.

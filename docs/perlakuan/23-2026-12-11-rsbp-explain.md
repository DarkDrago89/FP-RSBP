# 23 — Perintah `rsbp explain` untuk aktivitas explanation & justification (11 Des 2026)

**Pemicu.** Slide dosen menyebut *explanation and justification* sebagai program tambahan yang
membantu menjawab pertanyaan pengguna dan menunjukkan bagaimana kesimpulan dicapai dari basis
pengetahuan. Bahannya sudah ada (jalur `ISA*`, status, frekuensi, span bukti), tetapi belum ada
perintah yang merangkainya.

**Rancangan.**
- `rsbp explain --role "<peran>"` menjawab: apa kebutuhan peran ini, dan mengapa? Isinya ringkasan
  R1–R5 (domain peran beserta rantainya, teknologi eksplisit/kandidat, skill inti terhadap ambang,
  pelengkap beserta pemicunya, metode penetapan peran).
- `rsbp explain --role "<peran>" --entity <nama>` menjawab: mengapa entitas ini terkait peran ini?
  Isinya kesimpulan setiap aturan yang relevan, **termasuk penjelasan negatif** ("bukan skill inti:
  frekuensi 0 < 20"), ditambah kalimat lowongan asli dengan penyebutan bertanda `[[...]]`.
- Logika aturan **tidak ditulis ulang**: semua kesimpulan diambil dari `OfflineGraph` (cermin aturan
  Cypher). Kalimat split test tidak ditampilkan kecuali `--include-test`. Hitungan agregat memakai
  semua entri supaya sama dengan graf.
- Nama yang salah ditolak dengan saran terdekat (mis. `Lavarel` → Laravel).
- Keluaran: JSON (default), teks (`--teks`), dan `reports/explanation/<peran>__<entitas>.md`.

**Berkas.** `src/rsbp/explain.py` (baru), `src/rsbp/__main__.py` (perintah `explain`),
`tests/test_explain.py` (6 tes pada graf kecil yang angkanya dihitung manual; ditulis dulu dan gagal,
lalu lulus), `README.md` (tabel perintah).

**Verifikasi.**
- Semua tes repo lulus.
- Data nyata: Backend Developer + Laravel menghasilkan rantai Laravel → Backend Framework → Backend →
  Software Development, status eksplisit (61 entri), dan "bukan pelengkap karena sudah kebutuhan kuat".
  Cloud Engineer + Git menghasilkan **kandidat, bukan kebutuhan pasti**. Data Analyst + Debugging
  menghasilkan penjelasan negatif.
- Konsistensi dengan Neo4j: status teknologi implisit dan skill inti untuk **23 peran** dibandingkan
  dengan jawaban Neo4j, dan hasilnya **0 perbedaan**.

**Temuan yang dibuka oleh penjelasan.** Ringkasan Data Analyst menunjukkan pelengkap teratas
(Pengembangan Perangkat Lunak, JavaScript, Java) dipicu oleh skill generik (Bahasa Inggris, Berpikir
Analitis). Ini bukti konkret masalah hub di R4, yang menjadi tugas Maulana.

**Dokumen tugas.** Butir *Explanation & justification* di `docs/tugas/1–5`, `pembagian-tugas.md`
(4 salinan identik), dan Word v2 sekarang memakai `rsbp explain` (minimal 3 kesimpulan per peran,
termasuk satu negatif).

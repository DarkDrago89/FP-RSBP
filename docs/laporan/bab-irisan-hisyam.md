# Draf subbab irisan Infrastruktur & Keamanan (Hisyam)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/4-hisyam.md](irisan/4-hisyam.md).

## Profil kebutuhan peran irisan Infrastruktur & Keamanan

**DevOps Engineer** ditetapkan pada 56 entri (27 di korpus primer): 23 dari judul, 0 dari sebutan di kalimat, dan 33 dari domain dominan. Peran ini membutuhkan domain Cloud Computing dan DevOps. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Monitoring Sistem (10), CI/CD (9), Deployment Aplikasi (9), Pengembangan Perangkat Lunak (9), Praktik DevOps (8), Komunikasi (7), Troubleshooting (4), Containerization (3), Dokumentasi Teknis (3), Keamanan Informasi (3), Kerja Sama Tim (3), Pemecahan Masalah (3) dan Pengujian Otomatis (3). Teknologi yang paling sering disebut bersama peran ini: Git (9), Docker (8), AWS (4), Google Cloud Platform (3) dan Jenkins (3); total 12 teknologi eksplisit dan 23 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Kubernetes, Microsoft Azure dan Komputasi Awan.

*Catatan: peran ini hanya 56 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**Cloud Engineer** ditetapkan pada 17 entri (3 di korpus primer): 13 dari judul, 0 dari sebutan di kalimat, dan 4 dari domain dominan. Peran ini membutuhkan domain Cloud Computing dan DevOps. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Komunikasi (6), Komputasi Awan (5) dan Bahasa Inggris (3). Teknologi yang paling sering disebut bersama peran ini: AWS (4), Google Cloud Platform (3), Microsoft Azure (3), Kubernetes (2) dan Grafana (1); total 6 teknologi eksplisit dan 29 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Kubernetes, Google BigQuery dan Docker.

*Catatan: peran ini hanya 17 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**Security Engineer** ditetapkan pada 59 entri (14 di korpus primer): 39 dari judul, 0 dari sebutan di kalimat, dan 20 dari domain dominan. Peran ini membutuhkan domain Cybersecurity dan Networking & System Administration. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Keamanan Informasi (24), Analisis Data (10), Deployment Aplikasi (4), Code Review (3), Kecerdasan Buatan (3) dan Manajemen Basis Data (3). Teknologi yang paling sering disebut bersama peran ini: SIEM (4), Firewall (2), ISO 27001 (1) dan Splunk (1); total 4 teknologi eksplisit dan 24 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Arsitektur Microservices, Optimasi Performa Aplikasi dan Pengujian Perangkat Lunak.

*Catatan: peran ini hanya 59 entri, sehingga skill inti dan pelengkapnya mudah berubah oleh beberapa lowongan. Laporkan sebagai indikasi.*

**Network & System Administrator** ditetapkan pada 66 entri (28 di korpus primer): 28 dari judul, 0 dari sebutan di kalimat, dan 38 dari domain dominan. Peran ini membutuhkan domain Networking & System Administration. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Administrasi Jaringan (22), Administrasi Server (12), Troubleshooting (10), Komunikasi (8), Pemeliharaan Aplikasi (6), Keamanan Informasi (5) dan Internet of Things (4). Teknologi yang paling sering disebut bersama peran ini: Linux (13), Windows Server (7), LAN/WAN (7), Cisco (2) dan DNS (2); total 11 teknologi eksplisit dan 8 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Instalasi Perangkat, Pemecahan Masalah dan Kemauan Belajar.

**IT Support Specialist** ditetapkan pada 84 entri (74 di korpus primer): 3 dari judul, 7 dari sebutan di kalimat, dan 74 dari domain dominan. Peran ini membutuhkan domain IT Support dan Networking & System Administration. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Instalasi Perangkat (47), Troubleshooting (23), Dukungan Teknis (21) dan Pemeliharaan Aplikasi (10). Teknologi yang paling sering disebut bersama peran ini: Windows Server (2), Linux (1) dan Unix (1); total 3 teknologi eksplisit dan 16 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): JavaScript, jQuery dan PHP.

## Aturan R2 Teknologi implisit

**Representasi.** Teknologi yang berada di bawah domain yang dibutuhkan peran (`REQUIRES_DOMAIN` ← `ISA*`) disimpulkan terkait peran itu (kueri `implicit_technology`). Statusnya **eksplisit** bila pernah disebut bersama peran (`USES_TECH`), atau **kandidat** bila hanya dari taksonomi.

**Alasan desain.** Kandidat tidak dibatasi jumlahnya di aturan karena aturan ini memang menghasilkan *ruang* teknologi domain. Batasnya ada di pelaporan: kandidat tidak pernah disebut kebutuhan pasti. Kueri uji kini bisa mengharapkan status (`eksplisit`/`kandidat`), sehingga kandidat yang lolos sebagai kebutuhan akan gagal.

**Validasi.** 20 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 20 dari 20 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T12, T13, T15, T17, T21, T43, T46, T49.

**Contoh penjelasan.**

- *Mengapa Docker (Technology) terkait peran DevOps Engineer?* R2 Teknologi implisit ✓: Docker berada di bawah domain DevOps yang dibutuhkan DevOps Engineer (Docker → Container & Orchestration → DevOps) DAN disebut bersama peran ini di 8 entri, sehingga berstatus eksplisit.
  Kalimat bukti (`MEN-S0102`, primer): “Deployment menggunakan **Docker** AWS Ecosystem”
- *Mengapa Mercurial (Technology) terkait peran DevOps Engineer?* R2 Teknologi implisit ✓: Mercurial hanya disimpulkan dari taksonomi (Mercurial → Version Control → DevOps): domainnya dibutuhkan DevOps Engineer, tetapi Mercurial tidak pernah disebut bersama peran ini. Statusnya kandidat, bukan kebutuhan pasti.

## Validasi: verifikasi label dan analisis galat

Hisyam memverifikasi 57 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 49 galat ekstraksi pada entitas domain atau peran miliknya (21 di split uji). Porsi peran yang ditebak dari domain paling besar (11; 10 di antaranya entri primer tanpa judul), misalnya DevOps Engineer yang ditebak dari "CI/CD" atau "Git" dan IT Support Specialist dari "instalasi kabel network". Selebihnya alias yang belum ada (19) dan skill yang tidak disebut eksplisit (14), misalnya Dukungan Teknis (4). Rekap seluruh anggota ada di subbab 3.8.

## Tanggung jawab lintas: Impor Neo4j

- Impor idempoten (MERGE berdasarkan identitas lalu SET agregat). Impor kedua dengan data sama menghapus 0 relasi basi dan menghasilkan versi sama.
- Isi graf: Domain 55, JobRole 23, Skill 90, Technology 294. Relasi: CO_OCCURS_WITH 10.087, ISA 351, PART_OF 90, REQUIRES_DOMAIN 46, REQUIRES_SKILL 988, USES_TECH 1.395.
- Pemeriksaan keutuhan: 0 node ganda, 0 label atau relasi di luar skema, 0 siklus ISA, 0 self-loop CO_OCCURS_WITH, dan 0 node terisolasi.
- `rsbp infer`: 113/113 kueri uji lolos di Neo4j, 0 beda dengan cermin Python.


# Draf subbab irisan Web & Desain (Andie)

> Draf otomatis dari `scripts/tulis_bab_irisan.py` (kamus beku v2, 12 Des 2026). Angka diambil dari basis
> pengetahuan; rincian per peran dan penjelasan lengkap ada di [irisan/2-andie.md](irisan/2-andie.md).

## Profil kebutuhan peran irisan Web & Desain

**Backend Developer** ditetapkan pada 960 entri (54 di korpus primer): 881 dari judul, 10 dari sebutan di kalimat, dan 69 dari domain dominan. Peran ini membutuhkan domain Backend, Database dan Programming Language. Skill intinya (frekuensi ≥ 26 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (160), Pengembangan Backend (154), Komunikasi (59), Pemrograman Berorientasi Objek (55) dan Manajemen Basis Data (50). Teknologi yang paling sering disebut bersama peran ini: Java (130), .NET (88), JavaScript (87), SQL (86) dan PHP (78); total 63 teknologi eksplisit dan 26 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): jQuery, MongoDB dan Hibernate.

**Frontend Developer** ditetapkan pada 504 entri (36 di korpus primer): 437 dari judul, 3 dari sebutan di kalimat, dan 64 dari domain dominan. Peran ini membutuhkan domain Frontend, Programming Language dan UI/UX Design. Skill intinya (frekuensi ≥ 9 dan proporsi ≥ 5%) adalah Pengembangan Frontend (95), Perancangan UI/UX (41), Pemrograman Web (36), Pengembangan Perangkat Lunak (36) dan Desain Responsif (26). Teknologi yang paling sering disebut bersama peran ini: JavaScript (126), React (116), HTML (114), CSS (113) dan Angular (43); total 32 teknologi eksplisit dan 23 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Laravel, AJAX dan Firebase.

**Full Stack Developer** ditetapkan pada 422 entri (1 di korpus primer): 420 dari judul, 2 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Backend, Database dan Frontend. Skill intinya (frekuensi ≥ 9 dan proporsi ≥ 5%) adalah Pengembangan Perangkat Lunak (71), Pengembangan Frontend (62), Pengembangan Backend (58), Komunikasi (40), Pengembangan Full Stack (40) dan Pemrograman Web (25). Teknologi yang paling sering disebut bersama peran ini: HTML (52), CSS (46), React (42), MySQL (41) dan Laravel (33); total 46 teknologi eksplisit dan 36 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Bootstrap, CodeIgniter dan Hibernate.

**Web Developer** ditetapkan pada 337 entri (0 di korpus primer): 335 dari judul, 2 dari sebutan di kalimat, dan 0 dari domain dominan. Peran ini membutuhkan domain Backend dan Frontend. Skill intinya (frekuensi ≥ 8 dan proporsi ≥ 5%) adalah Pemrograman Web (62), Pengembangan Perangkat Lunak (32), Pengembangan Frontend (24), Perancangan UI/UX (23), Komunikasi (22), Kerja Sama Tim (21) dan Pengembangan Backend (19). Teknologi yang paling sering disebut bersama peran ini: CSS (63), HTML (51), WordPress (30), Laravel (27) dan React (25); total 31 teknologi eksplisit dan 35 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): Bootstrap, CodeIgniter dan AJAX.

**UI/UX Designer** ditetapkan pada 76 entri (12 di korpus primer): 44 dari judul, 2 dari sebutan di kalimat, dan 30 dari domain dominan. Peran ini membutuhkan domain UI/UX Design. Skill intinya (frekuensi ≥ 3 dan proporsi ≥ 5%) adalah Perancangan UI/UX (37), Kerja Sama Tim (7) dan Komunikasi (6). Teknologi yang paling sering disebut bersama peran ini: Adobe Photoshop (22), Figma (13), Adobe Illustrator (11), Sketch (6) dan Adobe XD (4); total 6 teknologi eksplisit dan 2 kandidat dari taksonomi. Pelengkap teratas (jumlah NPMI): JavaScript, WordPress dan HTML.

## Aturan R1 Pewarisan domain

**Representasi.** Teknologi mewarisi semua domain leluhurnya lewat `ISA*` (kueri `domain_inheritance`), dan skill lewat `PART_OF` lalu `ISA*`. Taksonomi bersifat DAG: teknologi multi-induk seperti Kotlin, Firebase, dan Splunk punya lebih dari satu jalur, dan semuanya dilaporkan.

**Alasan desain.** Gerbang `rsbp check-taxonomy` memastikan 0 siklus ISA dan 0 nama ganda antarlabel sebelum impor, karena siklus membuat `ISA*` tidak terbatas dan nama ganda membuat alias ambigu.

**Validasi.** 16 kueri uji di `data/annotation/kueri_uji_inferensi.csv` menguji aturan ini (termasuk kasus negatif); 16 dari 16 lolos, baik di cermin Python maupun di Neo4j.
Kasus negatif: T04, T06, T09, T38, T39.

**Contoh penjelasan.**

- *Mengapa Laravel (Technology) terkait peran Backend Developer?* R1 Pewarisan domain ✓: Laravel diwarisi ke domain lewat rantai ISA: Laravel → Backend Framework → Backend → Software Development
  Kalimat bukti (`MEN-S0093`, primer): “Pengembangan API **Lavarel**”
- *Mengapa Kotlin (Technology) terkait peran Mobile Developer?* R1 Pewarisan domain ✓: Kotlin diwarisi ke domain lewat rantai ISA: Kotlin → Mobile Development → Software Development; Kotlin → Programming Language → Software Development
  Kalimat bukti (`MEN-S0112`, primer): “Membantu pengembangan aplikasi Android menggunakan **Kotlin**/Java”

## Validasi: verifikasi label dan analisis galat

Andie memverifikasi 57 baris pemetaan label (skill) ke nama baku kamus dan menganalisis 43 galat ekstraksi pada entitas domain atau peran miliknya (13 di split uji). Hampir semua galat (28 dari 43) adalah skill yang disimpulkan dari teknologi web: Pengembangan Backend dari Node.js atau Laravel, Pengembangan Frontend dari React.js, dan Perancangan API dari REST API atau GraphQL. Tiga galat teknologi bukan masalah kamus: .NET dan Vue.js hanya ada di judul yang tidak dipindai ekstraktor, dan XML terpecah menjadi "XTM L". Rekap seluruh anggota ada di subbab 3.8.

## Tanggung jawab lintas: Gerbang `check-taxonomy`

- Dijalankan setiap kali kamus berubah dan sebelum impor. Hasil kamus beku v2: 55 domain, 294 teknologi, 90 skill, 23 peran, 1.606 alias, 351 relasi ISA, 0 siklus, dan 0 nama ganda antarlabel.
- Bentrok alias tertangkap gerbang ini saat perubahan v2: `antivirus` sudah alias Keamanan Informasi, sehingga teknologi Antivirus batal ditambah.


# Daftar verifikasi pemetaan label

Isi kolom `cek` di `data/annotation/verifikasi/verifikasi_<Nama>.csv`: tulis `ok` bila usulan
benar, atau tulis keputusan pengganti (nama baku dari kamus, `BARU`, `BARU: nama`, `BUANG`, atau
`Unknown` untuk peran). Panduan lengkap: `docs/evaluasi/pemetaan-label.md`.

| Anggota | Jumlah baris |
| --- | ---: |
| Agil | 54 |
| Andie | 57 |
| Pradipta | 57 |
| Hisyam | 57 |
| Maulana | 56 |

## Agil (54 baris)

| No | Jenis | Label asli | Usulan | Alasan / kandidat lain |
| ---: | --- | --- | --- | --- |
| 1 | technology | Amazon Web Services (AWS) | **AWS** | kandidat: REST API |
| 2 | technology | RDBMS | **BUANG** | kategori basis data, bukan teknologi bernama |
| 3 | technology | Ab Initio | **BARU** | perangkat ETL, belum ada di kamus |
| 4 | technology | Clojure | **BARU** | bahasa pemrograman, belum ada di kamus |
| 5 | technology | IPOS | **BARU** | perangkat lunak kasir (POS), belum ada di kamus |
| 6 | technology | Odoo Community Edition | **Odoo** | edisi dari Odoo |
| 7 | technology | Qt | **BARU** | framework C++, belum ada di kamus |
| 8 | role | Analis Data | **Data Analyst** | – |
| 9 | role | Pengembang Full Stack | **Full Stack Developer** | kandidat: Software Engineer |
| 10 | role | Spesialis Dukungan TI | **IT Support Specialist** | – |
| 11 | role | Pengembang Frontend | **Frontend Developer** | kandidat: Software Engineer |
| 12 | role | Administrator Database | **Database Administrator** | – |
| 13 | role | Administrator Sistem | **Network & System Administrator** | – |
| 14 | role | Pengembang Aplikasi | **Software Engineer** | pola 'application developer' |
| 15 | role | Teknisi Dukungan TI | **IT Support Specialist** | – |
| 16 | role | Administrator Jaringan | **Network & System Administrator** | – |
| 17 | role | Database Engineer | **Database Administrator** | pola 'database engineer' di jobrole.csv |
| 18 | role | Insinyur AI | **AI/ML Engineer** | – |
| 19 | role | Pengembang Backend | **Backend Developer** | kandidat: Software Engineer |
| 20 | role | Pengembang ERP | **ERP Developer** | kandidat: Software Engineer |
| 21 | role | Pengembang Java | **Backend Developer** | pola 'java developer' di jobrole.csv; kandidat: Software Engineer |
| 22 | role | Pengembang Perangkat Lunak | **Software Engineer** | – |
| 23 | role | Pengembang Website | **Web Developer** | kandidat: Software Engineer |
| 24 | role | Quality Assurance Engineer | **QA Engineer** | – |
| 25 | role | Staf Penjualan | **Unknown** | bukan peran TI di kamus |
| 26 | role | Administrator Website | **Unknown** | tidak ada peran kamus yang setara; alternatif Web Developer |
| 27 | role | Analis Biaya | **Unknown** | bukan peran TI di kamus |
| 28 | role | Analis Bisnis | **Business Analyst** | – |
| 29 | role | Analis Sistem | **Business Analyst** | pola 'analis sistem' di jobrole.csv |
| 30 | role | Analis Sistem Bisnis | **Business Analyst** | pola 'business system analyst' |
| 31 | role | Data Operations Engineer | **Data Engineer** | – |
| 32 | role | Desainer Multimedia | **Unknown** | desain multimedia bukan UI/UX |
| 33 | role | Desainer UI/UX | **UI/UX Designer** | – |
| 34 | role | Direktur Engineering | **Unknown** | tidak ada peran kamus yang setara; alternatif Project Manager |
| 35 | role | Instruktur Analisis Data | **Unknown** | peran pengajar; alternatif Data Analyst |
| 36 | role | IT Operations Engineer | **IT Support Specialist** | pola 'it operations' di jobrole.csv |
| 37 | role | IT Solutions Engineer | **IT Consultant** | pola 'solutions engineer' di jobrole.csv |
| 38 | role | Konsultan TI | **IT Consultant** | – |
| 39 | role | Koordinator Data | **Unknown** | judul 'Data Lead' tidak ada di kamus; alternatif Data Analyst |
| 40 | role | Machine Learning Engineer | **AI/ML Engineer** | – |
| 41 | role | Manajer Proyek TI | **Project Manager** | – |
| 42 | role | Manajer Risiko | **Unknown** | bukan peran TI di kamus |
| 43 | role | Pengembang .NET | **Backend Developer** | pola '.net developer' di jobrole.csv; kandidat: Software Engineer |
| 44 | role | Pengembang Aplikasi Mobile | **Mobile Developer** | kandidat: Software Engineer |
| 45 | role | Pengembang Backend Java | **Backend Developer** | kandidat: Software Engineer |
| 46 | role | Pengembang PHP | **Backend Developer** | pola 'php developer' di jobrole.csv; kandidat: Software Engineer |
| 47 | role | Pengembang Web .NET | **Web Developer** | label menyebut 'Web'; alternatif Backend Developer (pola '.net'); kandidat: Web Developer;Software Engineer |
| 48 | role | Penulis Dokumentasi Teknis | **Unknown** | tidak ada peran kamus yang setara |
| 49 | role | Petugas Pemeriksa Kualitas | **Unknown** | pemeriksaan barang, bukan QA perangkat lunak |
| 50 | role | Programmer .NET | **Backend Developer** | pola '.net developer' di jobrole.csv; kandidat: Software Engineer |
| 51 | role | Spesialis SEO | **Unknown** | tidak ada peran SEO di kamus |
| 52 | role | Teknisi Jaringan | **Network & System Administrator** | alternatif IT Support Specialist (pola 'teknisi') |
| 53 | role | Teknisi TI dan Jaringan | **IT Support Specialist** | – |
| 54 | role | Tenaga Profesional TI | **Unknown** | terlalu umum |

## Andie (57 baris)

| No | Jenis | Label asli | Usulan | Alasan / kandidat lain |
| ---: | --- | --- | --- | --- |
| 1 | skill | Konfigurasi perangkat jaringan | **Administrasi Jaringan** | alias 'konfigurasi jaringan' |
| 2 | skill | Pemasangan kabel jaringan | **Administrasi Jaringan** | alias 'instalasi jaringan' |
| 3 | skill | Pengelolaan kinerja jaringan | **Administrasi Jaringan** | kandidat: Optimasi Performa Aplikasi |
| 4 | skill | Administrasi sistem | **Administrasi Server** | kandidat: Administrasi Server;Administrasi Jaringan;Manajemen Basis Data |
| 5 | skill | Administrasi sistem Linux | **Administrasi Server** | – |
| 6 | skill | Konfigurasi sistem | **Administrasi Server** | kandidat: Administrasi Jaringan;Pemeliharaan Aplikasi |
| 7 | skill | Analisis kinerja bisnis | **Analisis Bisnis** | kandidat: Analisis Proses Bisnis;Optimasi Performa Aplikasi |
| 8 | skill | Analisis strategis | **Analisis Bisnis** | rekomendasi strategis bisnis |
| 9 | skill | Analisis tren | **Analisis Data** | – |
| 10 | skill | Pemrosesan data | **Analisis Data** | alias 'pengolahan data' |
| 11 | skill | Analisis data menggunakan spreadsheet | **Analisis Data;Pengolahan Spreadsheet** | label gabungan; kandidat: Analisis Data |
| 12 | skill | Analisis kebutuhan bisnis | **Analisis Kebutuhan** | alias 'kebutuhan bisnis'; kandidat: Analisis Bisnis;Analisis Proses Bisnis |
| 13 | skill | Analisis kebutuhan perangkat lunak | **Analisis Kebutuhan** | kandidat: Pengembangan Perangkat Lunak;Pengujian Perangkat Lunak;Instalasi Perangkat |
| 14 | skill | Analisis kebutuhan teknis | **Analisis Kebutuhan** | – |
| 15 | skill | Penyesuaian terhadap kebutuhan | **Analisis Kebutuhan** | – |
| 16 | skill | Validasi kebutuhan | **Analisis Kebutuhan** | kandidat: Analisis Kebutuhan |
| 17 | skill | Perancangan perangkat lunak | **Arsitektur Perangkat Lunak** | kandidat: Pengujian Perangkat Lunak;Instalasi Perangkat;Arsitektur Perangkat Lunak |
| 18 | skill | Perancangan sistem dengan ketersediaan tinggi | **Arsitektur Perangkat Lunak** | – |
| 19 | skill | Perancangan sistem dengan latensi rendah | **Arsitektur Perangkat Lunak** | – |
| 20 | skill | Perancangan sistem streaming | **Arsitektur Perangkat Lunak** | – |
| 21 | skill | Perancangan sistem yang mudah dikembangkan | **Arsitektur Perangkat Lunak** | – |
| 22 | skill | Pola perancangan perangkat lunak | **Arsitektur Perangkat Lunak** | design patterns paling dekat ke arsitektur perangkat lunak; kandidat: Pengujian Perangkat Lunak;Instalasi Perangkat;Arsitektur Perangkat Lunak |
| 23 | skill | Kemampuan berkomunikasi dalam bahasa Inggris | **Bahasa Inggris;Komunikasi** | label gabungan; kandidat: Komunikasi |
| 24 | skill | Desain grafis | **BARU: Desain Grafis** | desain grafis bukan perancangan UI/UX |
| 25 | skill | Desain multimedia | **BARU: Desain Grafis** | desain katalog, foto, video promosi |
| 26 | skill | Pengelolaan konfigurasi | **BARU: Manajemen Konfigurasi** | configuration management (DevOps); kandidat: Administrasi Jaringan;Manajemen Basis Data |
| 27 | skill | Pengelolaan kode sumber | **BARU: Pengelolaan Versi Kode** | teks: version control (Git) |
| 28 | skill | Pengelolaan versi kode | **BARU: Pengelolaan Versi Kode** | version control belum ada sebagai skill |
| 29 | skill | Pengambilan data menggunakan query | **BARU: Penulisan Query SQL** | menulis query belum ada di kamus (Optimasi Query lebih sempit) |
| 30 | skill | Penulisan dan penggunaan query SQL | **BARU: Penulisan Query SQL** | sama dengan 'Pengambilan data menggunakan query' |
| 31 | skill | Kemampuan berpikir analitis | **Berpikir Analitis** | – |
| 32 | skill | Akuntansi | **BUANG** | di luar cakupan kamus TI |
| 33 | skill | Analisis biaya | **BUANG** | di luar cakupan kamus TI |
| 34 | skill | Dukungan untuk tim proyek | **BUANG** | teks: konsultasi teknologi untuk tim; terlalu umum |
| 35 | skill | Fotografi produk | **BUANG** | di luar cakupan kamus TI |
| 36 | skill | Freelance project delivery | **BUANG** | status kerja lepas, bukan skill |
| 37 | skill | Komunikasi penjualan | **BUANG** | di luar cakupan kamus TI |
| 38 | skill | Konsultasi teknologi | **BUANG** | terlalu umum |
| 39 | skill | Kunjungan ke pelanggan | **BUANG** | di luar cakupan kamus TI |
| 40 | skill | Mengajar | **BUANG** | di luar cakupan kamus TI |
| 41 | skill | Negosiasi komersial | **BUANG** | di luar cakupan kamus TI |
| 42 | skill | Pelayanan pelanggan | **BUANG** | di luar cakupan kamus TI |
| 43 | skill | Pemasangan kabel listrik | **BUANG** | di luar cakupan kamus TI |
| 44 | skill | Pemasaran | **BUANG** | di luar cakupan kamus TI |
| 45 | skill | Pembuatan materi promosi | **BUANG** | di luar cakupan kamus TI |
| 46 | skill | Pemeriksaan barang | **BUANG** | di luar cakupan kamus TI |
| 47 | skill | Pemeriksaan inventaris | **BUANG** | di luar cakupan kamus TI |
| 48 | skill | Pemrograman dengan pemeriksaan tipe data | **BUANG** | turunan dari TypeScript yang sudah di kolom teknologi |
| 49 | skill | Pencarian calon pelanggan | **BUANG** | di luar cakupan kamus TI |
| 50 | skill | Pendidikan di bidang teknologi informasi | **BUANG** | syarat pendidikan, bukan skill |
| 51 | skill | Penentuan harga | **BUANG** | di luar cakupan kamus TI |
| 52 | skill | Penetapan batas toleransi risiko | **BUANG** | di luar cakupan kamus TI |
| 53 | skill | Pengalaman pelanggan | **BUANG** | di luar cakupan kamus TI |
| 54 | skill | Pengelolaan hubungan dengan klien | **BUANG** | di luar cakupan kamus TI |
| 55 | skill | Pengelolaan risiko | **BUANG** | di luar cakupan kamus TI |
| 56 | skill | Pengelolaan teknologi informasi | **BUANG** | IT management terlalu umum |
| 57 | skill | Pengembangan bisnis | **BUANG** | di luar cakupan kamus TI; kandidat: Analisis Kebutuhan;Analisis Proses Bisnis;Business Intelligence |

## Pradipta (57 baris)

| No | Jenis | Label asli | Usulan | Alasan / kandidat lain |
| ---: | --- | --- | --- | --- |
| 1 | skill | Pengembangan dengan framework | **BUANG** | terlalu umum |
| 2 | skill | Pengembangan dengan JavaScript | **BUANG** | turunan dari teknologi JavaScript/React yang sudah di kolom teknologi |
| 3 | skill | Pengembangan konsep | **BUANG** | terlalu umum; kandidat: Pola Arsitektur MVC/MVVM |
| 4 | skill | Pengembangan platform pelanggan | **BUANG** | nama tim/produk di judul, bukan skill |
| 5 | skill | Pengendalian kualitas | **BUANG** | teks: pengecekan barang, bukan QA perangkat lunak |
| 6 | skill | Penggunaan aplikasi perkantoran | **BUANG** | tercakup teknologi Microsoft Office di kolom teknologi |
| 7 | skill | Penilaian lokasi instalasi | **BUANG** | di luar cakupan kamus TI |
| 8 | skill | Penilaian risiko | **BUANG** | di luar cakupan kamus TI |
| 9 | skill | Peninjauan produk | **BUANG** | di luar cakupan kamus TI |
| 10 | skill | Penjualan | **BUANG** | di luar cakupan kamus TI |
| 11 | skill | Penyusunan anggaran | **BUANG** | di luar cakupan kamus TI |
| 12 | skill | Penyusunan penawaran harga | **BUANG** | di luar cakupan kamus TI |
| 13 | skill | Perencanaan keuangan | **BUANG** | di luar cakupan kamus TI |
| 14 | skill | Perkiraan biaya | **BUANG** | di luar cakupan kamus TI |
| 15 | skill | Prinsip akuntansi | **BUANG** | di luar cakupan kamus TI |
| 16 | skill | Produksi video | **BUANG** | di luar cakupan kamus TI |
| 17 | skill | Riset lokasi | **BUANG** | di luar cakupan kamus TI |
| 18 | skill | Sistem informasi sumber daya manusia | **BUANG** | dari judul HRIS; teks hanya menyebut Microsoft Office |
| 19 | skill | Survei lokasi | **BUANG** | di luar cakupan kamus TI |
| 20 | skill | Integrasi dan pengiriman berkelanjutan (CI/CD) | **CI/CD** | – |
| 21 | skill | Integrasi kode secara berkelanjutan | **CI/CD** | kandidat: Pengembangan Perangkat Lunak |
| 22 | skill | Otomatisasi proses build | **CI/CD** | build automation |
| 23 | skill | Otomatisasi rilis perangkat lunak | **CI/CD** | kandidat: Pengujian Perangkat Lunak;Instalasi Perangkat;Arsitektur Perangkat Lunak |
| 24 | skill | Pengiriman perangkat lunak secara berkelanjutan | **CI/CD** | continuous delivery; kandidat: Pengujian Perangkat Lunak;Instalasi Perangkat;Arsitektur Perangkat Lunak |
| 25 | skill | Pengelolaan konfigurasi perangkat lunak | **CI/CD;BARU: Pengelolaan Versi Kode** | teks: continuous integration dan version control; kandidat: Pengembangan Perangkat Lunak;Pengujian Perangkat Lunak;Arsitektur Perangkat Lunak |
| 26 | skill | Pengembangan komponen yang dapat digunakan kembali | **Clean Code** | reusable components; alternatif BUANG |
| 27 | skill | Peninjauan kode program | **Code Review** | alias 'meninjau kode' |
| 28 | skill | Pengemasan aplikasi dalam container | **Containerization** | – |
| 29 | skill | Penelusuran dan perbaikan kesalahan program | **Debugging** | – |
| 30 | skill | Otomatisasi deployment | **Deployment Aplikasi;CI/CD** | label gabungan |
| 31 | skill | Penerapan aplikasi di layanan cloud | **Deployment Aplikasi;Komputasi Awan** | label gabungan; kandidat: Deployment Aplikasi |
| 32 | skill | Perancangan tampilan responsif | **Desain Responsif** | – |
| 33 | skill | Perancangan website responsif | **Desain Responsif** | – |
| 34 | skill | Penulisan dokumentasi teknis | **Dokumentasi Teknis** | – |
| 35 | skill | Penyusunan dokumentasi teknis | **Dokumentasi Teknis** | – |
| 36 | skill | Penyusunan prosedur kerja | **Dokumentasi Teknis** | teks: mendokumentasi prosedur teknis |
| 37 | skill | Dukungan kepada pengguna | **Dukungan Teknis** | alias 'support pengguna' |
| 38 | skill | Dukungan perangkat lunak TI | **Dukungan Teknis** | kandidat: Pengujian Perangkat Lunak;Instalasi Perangkat;Arsitektur Perangkat Lunak |
| 39 | skill | Dukungan sistem kasir (POS) | **Dukungan Teknis** | memastikan perangkat kasir berfungsi |
| 40 | skill | Operasional TI di lingkungan ritel | **Dukungan Teknis** | alias 'operasional it' |
| 41 | skill | Pelatihan pengguna | **Dukungan Teknis** | – |
| 42 | skill | Pendampingan klien | **Dukungan Teknis** | – |
| 43 | skill | Pengelolaan perjanjian tingkat layanan (SLA) | **Dukungan Teknis** | SLA layanan TI |
| 44 | skill | Operasional data | **Entri dan Administrasi Data** | operasi data harian |
| 45 | skill | Pengelolaan pipeline data | **ETL & Pipeline Data** | kandidat: Manajemen Basis Data;CI/CD |
| 46 | skill | Pengembangan pipeline data | **ETL & Pipeline Data** | kandidat: Perancangan Basis Data;CI/CD |
| 47 | skill | Dukungan perangkat keras TI | **Instalasi Perangkat** | alias 'perangkat keras' |
| 48 | skill | Instalasi infrastruktur fisik | **Instalasi Perangkat** | kandidat: Instalasi Perangkat |
| 49 | skill | Perbaikan perangkat keras | **Instalasi Perangkat** | alias 'perbaikan komputer' |
| 50 | skill | Integrasi layanan web | **Integrasi Sistem** | teks: paham SOAP |
| 51 | skill | Pengelolaan komunikasi antarlayanan | **Integrasi Sistem** | teks: Kafka/RabbitMQ (pertukaran pesan antarlayanan) |
| 52 | skill | Autentikasi | **Keamanan Informasi** | autentikasi bagian dari keamanan aplikasi |
| 53 | skill | Penerapan pembaruan keamanan | **Keamanan Informasi** | – |
| 54 | skill | Pengelolaan identitas dan hak akses | **Keamanan Informasi** | teks: authentication |
| 55 | skill | Perlindungan data | **Keamanan Informasi** | alias 'pengamanan data' |
| 56 | skill | Penerapan sistem AI | **Kecerdasan Buatan** | kandidat: Deployment Aplikasi |
| 57 | skill | Pengembangan AI | **Kecerdasan Buatan** | kandidat: Kecerdasan Buatan;Generative AI |

## Hisyam (57 baris)

| No | Jenis | Label asli | Usulan | Alasan / kandidat lain |
| ---: | --- | --- | --- | --- |
| 1 | skill | Pengembangan fitur berbasis AI | **Kecerdasan Buatan** | – |
| 2 | skill | Rekayasa kecerdasan buatan | **Kecerdasan Buatan** | kandidat: Generative AI |
| 3 | skill | Kemampuan belajar dan beradaptasi dengan cepat | **Kemauan Belajar** | alias 'cepat belajar' |
| 4 | skill | Kemampuan beradaptasi dengan teknologi | **Kemauan Belajar** | – |
| 5 | skill | Kepemimpinan tim | **Kepemimpinan** | alias 'memimpin tim'; kandidat: Kerja Sama Tim |
| 6 | skill | Kepemimpinan tim engineering | **Kepemimpinan** | – |
| 7 | skill | Pengelolaan tim lintas fungsi | **Kepemimpinan** | – |
| 8 | skill | Kepemimpinan tim Agile | **Kepemimpinan;Metodologi Agile** | label gabungan; kandidat: Metodologi Agile |
| 9 | skill | Manajemen rekayasa perangkat lunak | **Kepemimpinan;Pengembangan Perangkat Lunak** | label gabungan; kandidat: Instalasi Perangkat;Pengujian Perangkat Lunak;Arsitektur Perangkat Lunak |
| 10 | skill | Kolaborasi dalam pengembangan kode | **Kerja Sama Tim** | – |
| 11 | skill | Kolaborasi dengan pemangku kepentingan | **Kerja Sama Tim** | – |
| 12 | skill | Kolaborasi dengan tim backend | **Kerja Sama Tim** | – |
| 13 | skill | Kolaborasi dengan tim DevOps | **Kerja Sama Tim** | – |
| 14 | skill | Kolaborasi dengan tim frontend | **Kerja Sama Tim** | – |
| 15 | skill | Kolaborasi lintas tim | **Kerja Sama Tim** | – |
| 16 | skill | Koordinasi dengan pihak bisnis | **Kerja Sama Tim** | alias 'koordinasi' |
| 17 | skill | Kolaborasi dalam analisis bisnis | **Kerja Sama Tim;Analisis Bisnis** | label gabungan; kandidat: Analisis Bisnis;Analisis Proses Bisnis |
| 18 | skill | Kolaborasi dalam analisis sistem | **Kerja Sama Tim;Pemodelan Sistem** | label gabungan; alias 'analisis sistem'; kandidat: Pemodelan Sistem |
| 19 | skill | Ketelitian terhadap detail | **Ketelitian** | – |
| 20 | skill | Komunikasi dengan pemangku kepentingan | **Komunikasi** | – |
| 21 | skill | Komunikasi teknis | **Komunikasi** | – |
| 22 | skill | Komunikasi tertulis | **Komunikasi** | – |
| 23 | skill | Mendengarkan secara aktif | **Komunikasi** | alias 'mendengarkan aktif' |
| 24 | skill | Pengelolaan hubungan dengan pemangku kepentingan | **Komunikasi** | – |
| 25 | skill | Konversi model machine learning untuk dijalankan langsung pada perangkat | **Machine Learning** | on-device model conversion |
| 26 | skill | Optimasi model | **Machine Learning** | kandidat: Perancangan Basis Data;Optimasi Query |
| 27 | skill | Penerapan model machine learning | **Machine Learning** | – |
| 28 | skill | Pengembangan pipeline machine learning | **Machine Learning** | – |
| 29 | skill | Migrasi database | **Manajemen Basis Data** | kandidat: Perancangan Basis Data;Basis Data Relasional;Optimasi Query |
| 30 | skill | Operasional database | **Manajemen Basis Data** | kandidat: Perancangan Basis Data;Dukungan Teknis;Basis Data Relasional |
| 31 | skill | Pencadangan data | **Manajemen Basis Data** | alias 'backup data' |
| 32 | skill | Pengelolaan pencadangan data | **Manajemen Basis Data** | alias 'backup data' |
| 33 | skill | Pengelolaan database relasional | **Manajemen Basis Data;Basis Data Relasional** | label gabungan; kandidat: Manajemen Basis Data;Basis Data NoSQL;Perancangan Basis Data |
| 34 | skill | Rekayasa database | **Manajemen Basis Data;Perancangan Basis Data** | label gabungan; kandidat: Manajemen Basis Data;Perancangan Basis Data;Basis Data Relasional |
| 35 | skill | Pelaksanaan dan penyelesaian proyek | **Manajemen Proyek** | – |
| 36 | skill | Pengelolaan produk | **Manajemen Proyek** | pola 'product management' di Project Manager; kandidat: Manajemen Basis Data |
| 37 | skill | Pengembangan secara bertahap dan berulang | **Metodologi Agile** | teks: Agile Development |
| 38 | skill | Pemantauan dan evaluasi | **Monitoring Sistem** | teks: monitoring and evaluation; alternatif BUANG (konteks program, bukan sistem) |
| 39 | skill | Pemantauan kinerja sistem | **Monitoring Sistem** | kandidat: Optimasi Performa Aplikasi |
| 40 | skill | Pencegahan insiden | **Monitoring Sistem** | teks: memantau server untuk menghindari downtime |
| 41 | skill | Pengelolaan ketersediaan sistem | **Monitoring Sistem** | uptime server |
| 42 | skill | Pemantauan jaringan | **Monitoring Sistem;Administrasi Jaringan** | label gabungan; kandidat: Administrasi Jaringan |
| 43 | skill | Pemantauan server | **Monitoring Sistem;Administrasi Server** | label gabungan; kandidat: Administrasi Server |
| 44 | skill | Operasional sistem terintegrasi | **Monitoring Sistem;Manajemen Basis Data** | teks: mengoperasikan dan memonitor sistem database |
| 45 | skill | Pemantauan database | **Monitoring Sistem;Manajemen Basis Data** | label gabungan; kandidat: Monitoring Sistem;Perancangan Basis Data;Basis Data Relasional |
| 46 | skill | Optimasi mesin pencari (SEO) | **Optimasi Mesin Pencari** | – |
| 47 | skill | Optimasi SEO pada halaman website (on-page) | **Optimasi Mesin Pencari** | – |
| 48 | skill | Penyusunan strategi SEO | **Optimasi Mesin Pencari** | – |
| 49 | skill | Riset kata kunci | **Optimasi Mesin Pencari** | riset kata kunci SEO |
| 50 | skill | SEO di luar halaman website (off-page) | **Optimasi Mesin Pencari** | – |
| 51 | skill | Analisis performa website | **Optimasi Performa Aplikasi** | alias 'kecepatan web' |
| 52 | skill | Optimasi aplikasi lintas platform | **Optimasi Performa Aplikasi** | – |
| 53 | skill | Optimasi kinerja aplikasi | **Optimasi Performa Aplikasi** | – |
| 54 | skill | Optimasi kinerja sistem | **Optimasi Performa Aplikasi** | alias 'kinerja sistem' |
| 55 | skill | Penyetelan kinerja sistem | **Optimasi Performa Aplikasi** | – |
| 56 | skill | Optimasi query SQL | **Optimasi Query** | – |
| 57 | skill | Pelaporan pekerjaan | **Pelaporan Data** | – |

## Maulana (56 baris)

| No | Jenis | Label asli | Usulan | Alasan / kandidat lain |
| ---: | --- | --- | --- | --- |
| 1 | skill | Penyusunan laporan | **Pelaporan Data** | alias 'menyusun laporan' |
| 2 | skill | Penyusunan laporan data | **Pelaporan Data** | – |
| 3 | skill | Penyusunan laporan teknis | **Pelaporan Data** | – |
| 4 | skill | Pemeliharaan perangkat lunak | **Pemeliharaan Aplikasi** | kandidat: Pengembangan Perangkat Lunak;Pengujian Perangkat Lunak;Instalasi Perangkat |
| 5 | skill | Pemeliharaan plugin | **Pemeliharaan Aplikasi** | – |
| 6 | skill | Penerapan perubahan sistem | **Pemeliharaan Aplikasi** | teks: perubahan program sesuai kebutuhan |
| 7 | skill | Pemeliharaan website | **Pemeliharaan Aplikasi;Pemrograman Web** | label gabungan; kandidat: Pemrograman Web |
| 8 | skill | Pengelolaan website | **Pemeliharaan Aplikasi;Pemrograman Web** | website management; kandidat: Manajemen Basis Data;Perancangan UI/UX;Administrasi Server |
| 9 | skill | Pengembangan aplikasi web | **Pemrograman Web** | alias 'aplikasi web'; kandidat: Pemrograman Web;Pengembangan Aplikasi Mobile;Pengembangan Backend |
| 10 | skill | Pengembangan aplikasi web dengan Java | **Pemrograman Web** | Java sudah di kolom teknologi; kandidat: Pengembangan Perangkat Lunak |
| 11 | skill | Pengembangan Progressive Web App (PWA) | **Pemrograman Web** | PWA adalah aplikasi web |
| 12 | skill | Perancangan aplikasi web | **Pemrograman Web;Pemodelan Sistem** | alias 'aplikasi web' dan 'perancangan sistem'; kandidat: Pemodelan Sistem |
| 13 | skill | Analisis big data | **Pemrosesan Big Data;Analisis Data** | label gabungan; kandidat: Analisis Data |
| 14 | skill | Pemahaman platform mobile | **Pengembangan Aplikasi Mobile** | – |
| 15 | skill | Pengembangan aplikasi lintas platform | **Pengembangan Aplikasi Mobile** | teks: Flutter/React Native; kandidat: Pengembangan Aplikasi Mobile |
| 16 | skill | Pengembangan aplikasi mobile dan backend | **Pengembangan Aplikasi Mobile;Pengembangan Backend** | label gabungan; kandidat: Pengembangan Backend;Pengembangan Perangkat Lunak |
| 17 | skill | Pemrograman PHP | **Pengembangan Backend** | PHP sudah di kolom teknologi |
| 18 | skill | Pengembangan JavaScript di sisi server | **Pengembangan Backend** | alias 'sisi server' |
| 19 | skill | Pemrograman frontend | **Pengembangan Frontend** | kandidat: Pemrograman Web |
| 20 | skill | Pengembangan frontend dan backend | **Pengembangan Frontend;Pengembangan Backend** | label gabungan; kandidat: Pengembangan Frontend |
| 21 | skill | Pemrograman | **Pengembangan Perangkat Lunak** | pemrograman umum; kamus tidak punya skill 'Pemrograman' |
| 22 | skill | Pengembangan aplikasi desktop | **Pengembangan Perangkat Lunak** | kandidat: Pengembangan Aplikasi Mobile |
| 23 | skill | Pengembangan aplikasi perusahaan | **Pengembangan Perangkat Lunak** | kandidat: Pengembangan Aplikasi Mobile |
| 24 | skill | Pengembangan perangkat lunak perusahaan | **Pengembangan Perangkat Lunak** | kandidat: SDLC;Pengujian Perangkat Lunak;Instalasi Perangkat |
| 25 | skill | Technical specification implementation | **Pengembangan Perangkat Lunak** | mengembangkan aplikasi sesuai spesifikasi teknis |
| 26 | skill | Pengembangan perangkat lunak dengan metode Agile | **Pengembangan Perangkat Lunak;Metodologi Agile** | label gabungan; kandidat: Metodologi Agile;SDLC |
| 27 | skill | Pemeriksaan perubahan sistem | **Pengujian Perangkat Lunak** | pengujian setelah pembaruan sistem |
| 28 | skill | Pengujian API | **Pengujian Perangkat Lunak** | kandidat: Pengujian Perangkat Lunak |
| 29 | skill | Pengujian penerimaan pengguna (UAT) | **Pengujian Perangkat Lunak** | UAT |
| 30 | skill | Pengujian regresi | **Pengujian Perangkat Lunak** | – |
| 31 | skill | Penjaminan kualitas | **Pengujian Perangkat Lunak** | Quality Assurance |
| 32 | skill | Validasi sistem | **Pengujian Perangkat Lunak** | alias 'pengujian sistem'; kandidat: Pemeliharaan Aplikasi |
| 33 | skill | Validasi sistem di lingkungan produksi | **Pengujian Perangkat Lunak** | teks: uji coba API UAT/produksi |
| 34 | skill | Pengembangan layanan RESTful | **Perancangan API** | – |
| 35 | skill | Pengembangan REST API | **Perancangan API** | – |
| 36 | skill | Protokol komunikasi API | **Perancangan API** | teks: paham SOAP |
| 37 | skill | Pemodelan data | **Perancangan Basis Data** | data modeling = merancang struktur data; kandidat: Pemodelan Prediktif |
| 38 | skill | Perancangan produk digital | **Perancangan UI/UX** | teks: konsep visual menjadi produk digital |
| 39 | skill | Perancangan visual | **Perancangan UI/UX** | alias 'rancangan tampilan' |
| 40 | skill | Arsitektur Model-View-Controller (MVC) | **Pola Arsitektur MVC/MVVM** | – |
| 41 | skill | Penyusunan dan penyampaian presentasi | **Presentasi** | – |
| 42 | skill | Pengolahan dan pengelolaan infrastruktur data | **Rekayasa Data** | pekerjaan infrastruktur data; kandidat: Analisis Data;Manajemen Basis Data;Pemrosesan Big Data |
| 43 | skill | Perancangan yang berfokus pada kebutuhan pengguna | **Riset Pengguna;Perancangan UI/UX** | user-centered design |
| 44 | skill | Pengembangan sepanjang siklus hidup perangkat lunak | **SDLC** | kandidat: Pengembangan Perangkat Lunak |
| 45 | skill | Konfigurasi aplikasi | **Sistem ERP** | teks: konfigurasi produk SAP; kandidat: Administrasi Jaringan |
| 46 | skill | Konfigurasi sistem ERP | **Sistem ERP** | – |
| 47 | skill | Kustomisasi Odoo | **Sistem ERP** | Odoo sudah dicatat di kolom teknologi |
| 48 | skill | Pengembangan sistem ERP | **Sistem ERP** | kandidat: Sistem ERP |
| 49 | skill | Penggunaan sistem SAP | **Sistem ERP** | – |
| 50 | skill | Analisis akar penyebab masalah | **Troubleshooting** | alias 'akar masalah' |
| 51 | skill | Analisis insiden | **Troubleshooting** | analisis awal insiden TI |
| 52 | skill | Eskalasi penanganan insiden | **Troubleshooting** | – |
| 53 | skill | Identifikasi dan penentuan prioritas insiden | **Troubleshooting** | – |
| 54 | skill | Penanganan masalah perangkat keras dan perangkat lunak | **Troubleshooting** | kandidat: Instalasi Perangkat |
| 55 | skill | Penanganan masalah teknis | **Troubleshooting** | – |
| 56 | skill | Penanganan masalah perangkat keras komputer | **Troubleshooting;Instalasi Perangkat** | alias 'perbaikan komputer'; kandidat: Instalasi Perangkat |

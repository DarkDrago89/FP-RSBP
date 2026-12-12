// Explanation & justification di Neo4j Browser (semua anggota).
// Menjawab "MENGAPA kesimpulan ini muncul?" untuk satu peran dan satu entitas (Skill/Technology),
// memakai pola yang SAMA dengan aturan di 10-inferensi.cypher. Hasilnya dicocokkan otomatis dengan
// `rsbp explain` oleh scripts/cek_kueri_penjelasan.py.
//
// Setiap blok diawali "// name: <id>". Kueri jelaskan_* mengembalikan tabel (angka, status, alasan);
// kueri graf_* mengembalikan jalur untuk digambar (pakai untuk screenshot).
// Set parameter dulu, misalnya:
//   :param role => 'Backend Developer'
//   :param entity => 'Laravel'
//   :param min_frequency => 26        // ambang skill inti peran ini: lihat `rsbp explain --role ...`
//   :param min_share => 0.05          //   atau reports/inference/distribusi_frekuensi.json
//   :param min_weight => 3
//   :param limit => 10
// Kalimat lowongan asli TIDAK ada di Neo4j (hanya 4 label sesuai skema). Untuk justifikasi kalimat,
// pakai `rsbp explain --role ... --entity ... --teks` (membaca evidence.csv).

// name: jelaskan_pewarisan
// E1 - Pewarisan domain: semua rantai dari entitas sampai domain akar.
// Technology naik lewat ISA; Skill masuk domain lewat PART_OF lalu naik lewat ISA.
MATCH (e {name: $entity}) WHERE e:Technology OR e:Skill
MATCH p = (e)-[:ISA|PART_OF]->(:Domain)-[:ISA*0..]->(akar:Domain)
WHERE NOT (akar)-[:ISA]->(:Domain)
RETURN e.name AS entitas, labels(e)[0] AS jenis, [n IN nodes(p) | n.name] AS jalur, length(p) AS jarak
ORDER BY jarak DESC, jalur;

// name: jelaskan_teknologi_implisit
// E2 - Teknologi implisit: apakah teknologi berada di bawah domain yang dibutuhkan peran (ISA*),
// dan apakah pernah disebut bersama peran (USES_TECH). Tanpa USES_TECH statusnya kandidat.
MATCH (r:JobRole {name: $role}), (t:Technology {name: $entity})
OPTIONAL MATCH (r)-[:REQUIRES_DOMAIN]->(d:Domain)
OPTIONAL MATCH p = (t)-[:ISA*1..]->(d)
WITH r, t, p ORDER BY length(p)
WITH r, t, collect(p)[0] AS jalur_terpendek,
     collect(DISTINCT CASE WHEN p IS NOT NULL THEN last(nodes(p)).name END) AS domain_peran
OPTIONAL MATCH (r)-[u:USES_TECH]->(t)
WITH r, t, jalur_terpendek, domain_peran, coalesce(u.frequency, 0) AS bukti_eksplisit
RETURN t.name AS teknologi, r.name AS peran, domain_peran,
       CASE WHEN jalur_terpendek IS NULL THEN [] ELSE [n IN nodes(jalur_terpendek) | n.name] END AS jalur,
       bukti_eksplisit,
       CASE WHEN jalur_terpendek IS NULL THEN 'tidak disimpulkan'
            WHEN bukti_eksplisit = 0 THEN 'kandidat' ELSE 'eksplisit' END AS status,
       CASE WHEN jalur_terpendek IS NULL
              THEN t.name + ' tidak berada di bawah domain yang dibutuhkan ' + r.name
            WHEN bukti_eksplisit = 0
              THEN 'Hanya dari taksonomi: kandidat, bukan kebutuhan pasti'
            ELSE 'Di bawah domain peran DAN disebut bersama peran di ' + toString(bukti_eksplisit) + ' entri'
       END AS alasan;

// name: jelaskan_skill_inti
// E3 - Skill inti: frekuensi REQUIRES_SKILL dan proporsinya dibandingkan dengan ambang.
// Skill yang tidak pernah muncul pada peran tetap dijawab (frekuensi 0) supaya ada penjelasan negatif.
MATCH (r:JobRole {name: $role}), (s:Skill {name: $entity})
OPTIONAL MATCH (r)-[q:REQUIRES_SKILL]->(s)
WITH r, s, coalesce(q.frequency, 0) AS frekuensi
WITH r, s, frekuensi, toFloat(frekuensi) / r.frequency AS proporsi
RETURN s.name AS skill, r.name AS peran, frekuensi, r.frequency AS entri_peran, round(proporsi, 4) AS proporsi,
       $min_frequency AS ambang_frekuensi, $min_share AS ambang_proporsi,
       frekuensi >= $min_frequency AND proporsi >= $min_share AS skill_inti,
       CASE WHEN frekuensi >= $min_frequency AND proporsi >= $min_share THEN 'Memenuhi kedua ambang'
            WHEN frekuensi < $min_frequency AND proporsi < $min_share THEN 'Frekuensi dan proporsi di bawah ambang'
            WHEN frekuensi < $min_frequency THEN 'Frekuensi di bawah ambang'
            ELSE 'Proporsi di bawah ambang' END AS alasan;

// name: jelaskan_pelengkap
// E4 - Pelengkap: skor = jumlah NPMI lima kebutuhan kuat peran (frekuensi >= ambang) terkuat, dengan
// NPMI = ln(lift) / ln(N / bobot), lift = bobot * N / (frek_x * frek_y) dan N = $total_entries;
// pemicu diurutkan dari NPMI terbesar, dan lima teratas itulah yang ditampilkan sebagai alasan.
// Peringkat dihitung di antara semua calon seperti aturan complementary (urut skor lalu nama).
MATCH (r:JobRole {name: $role}), (y {name: $entity}) WHERE y:Skill OR y:Technology
CALL (r) {
  MATCH (r)-[q:REQUIRES_SKILL|USES_TECH]->(x) WHERE q.frequency >= $min_frequency
  MATCH (x)-[c:CO_OCCURS_WITH]-(z) WHERE (z:Skill OR z:Technology) AND c.weight >= $min_weight
  OPTIONAL MATCH (r)-[q2:REQUIRES_SKILL|USES_TECH]->(z)
  WITH z, x, c, q2 WHERE q2 IS NULL OR q2.frequency < $min_frequency
  WITH z, x, log(toFloat(c.weight) * $total_entries / (x.frequency * z.frequency))
             / log(toFloat($total_entries) / c.weight) AS npmi
  ORDER BY npmi DESC, x.name
  WITH z, collect(npmi) AS nilai, collect(x.name) AS pemicu
  RETURN z.name AS nama, round(reduce(s = 0.0, v IN nilai[..5] | s + v), 3) AS skor, pemicu
}
WITH r, y, collect({nama: nama, skor: skor, pemicu: pemicu}) AS semua
WITH r, y, semua, head([s IN semua WHERE s.nama = y.name]) AS e
OPTIONAL MATCH (r)-[q3:REQUIRES_SKILL|USES_TECH]->(y)
WITH r, y, semua, e, coalesce(max(q3.frequency), 0) AS frekuensi_peran
WITH r, y, e, frekuensi_peran,
     CASE WHEN e IS NULL THEN null
          ELSE 1 + size([s IN semua WHERE s.skor > e.skor OR (s.skor = e.skor AND s.nama < e.nama)]) END AS peringkat
RETURN y.name AS entitas, r.name AS peran, frekuensi_peran, coalesce(e.skor, 0) AS skor, peringkat,
       coalesce(e.pemicu, [])[..5] AS karena,
       CASE WHEN frekuensi_peran >= $min_frequency THEN 'sudah kebutuhan kuat'
            WHEN e IS NOT NULL AND peringkat <= $limit THEN 'pelengkap'
            ELSE 'bukan pelengkap' END AS status;

// name: jelaskan_peran
// E5 - Ringkasan peran: jumlah entri (gabungan dan primer) dan domain yang dibutuhkan beserta rantainya.
// Rincian METODE penetapan peran (judul/kalimat/domain dominan) tidak disimpan di Neo4j;
// lihat `rsbp explain --role ...` (membaca entry_predictions.csv).
MATCH (r:JobRole {name: $role})-[:REQUIRES_DOMAIN]->(d:Domain)
OPTIONAL MATCH p = (d)-[:ISA*0..]->(akar:Domain) WHERE NOT (akar)-[:ISA]->(:Domain)
RETURN r.name AS peran, r.frequency AS entri, r.frequency_primary AS entri_primer,
       d.name AS domain, [n IN nodes(p) | n.name] AS rantai
ORDER BY domain;

// name: graf_penjelasan_teknologi
// Gambar E1+E2: peran -> domain <- ISA* <- teknologi, ditambah relasi USES_TECH bila ada.
MATCH (r:JobRole {name: $role})-[rd:REQUIRES_DOMAIN]->(d:Domain)
MATCH p = (t:Technology {name: $entity})-[:ISA*1..]->(d)
OPTIONAL MATCH u = (r)-[:USES_TECH]->(t)
RETURN r, rd, p, u;

// name: graf_penjelasan_skill
// Gambar E1+E3: peran -[REQUIRES_SKILL {frequency}]-> skill -[PART_OF]-> domain -[ISA*]-> akar.
MATCH (r:JobRole {name: $role}), (s:Skill {name: $entity})
OPTIONAL MATCH q = (r)-[:REQUIRES_SKILL]->(s)
OPTIONAL MATCH p = (s)-[:PART_OF]->(:Domain)-[:ISA*0..]->(akar:Domain) WHERE NOT (akar)-[:ISA]->(:Domain)
RETURN r, s, q, p;

// name: graf_penjelasan_pelengkap
// Gambar E4: lima kebutuhan kuat peran terkuat (NPMI tertinggi) yang membentuk skor rekomendasi,
// beserta bobot co-occurrence-nya; sama dengan kolom karena di tabel jelaskan_pelengkap.
MATCH (r:JobRole {name: $role})-[q:REQUIRES_SKILL|USES_TECH]->(x)-[c:CO_OCCURS_WITH]-(y {name: $entity})
WHERE q.frequency >= $min_frequency AND c.weight >= $min_weight
WITH r, q, x, c, y, log(toFloat(c.weight) * $total_entries / (x.frequency * y.frequency))
                    / log(toFloat($total_entries) / c.weight) AS npmi
ORDER BY npmi DESC, x.name
LIMIT 5
RETURN r, q, x, c, y;

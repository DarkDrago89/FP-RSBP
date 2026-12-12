// Aturan inferensi FP-RSBP (bagian Hisyam).
// Setiap blok diawali "// name: <id>" dan dibaca oleh rsbp/inference.py.
// Untuk Neo4j Browser, set parameter terlebih dahulu, misalnya:
//   :param technology => 'Laravel'
//   :param role => 'Backend Developer'
//   :param min_frequency => 5
//   :param min_share => 0.05
//   :param min_weight => 3
//   :param limit => 10
//   :param total_entries => 9710
// Hasil inferensi dihitung saat kueri (tidak disimpan sebagai relasi baru) agar
// kandidat hasil penalaran tidak tercampur dengan bukti eksplisit.

// name: domain_inheritance
// Aturan 1 - Pewarisan domain: Technology -[:ISA*]-> Domain berarti teknologi termasuk domain itu.
MATCH p = (t:Technology {name: $technology})-[:ISA*1..]->(d:Domain)
RETURN t.name AS teknologi, d.name AS domain, length(p) AS jarak,
       [n IN nodes(p) | n.name] AS jalur
ORDER BY jarak, domain;

// name: implicit_technology
// Aturan 2 - Kebutuhan teknologi implisit: JobRole -[:REQUIRES_DOMAIN]-> Domain <-[:ISA*]- Technology.
// Status 'kandidat' = hanya dari taksonomi, belum pernah disebut bersama peran ini di korpus.
MATCH (r:JobRole {name: $role})-[:REQUIRES_DOMAIN]->(d:Domain)
MATCH p = (t:Technology)-[:ISA*1..]->(d)
WITH r, t, min(length(p)) AS jarak, collect(DISTINCT d.name) AS domain_peran
OPTIONAL MATCH (r)-[u:USES_TECH]->(t)
RETURN t.name AS teknologi, domain_peran, jarak,
       coalesce(u.frequency, 0) AS bukti_eksplisit, t.frequency AS frekuensi_korpus,
       CASE WHEN u IS NULL THEN 'kandidat' ELSE 'eksplisit' END AS status
ORDER BY bukti_eksplisit DESC, frekuensi_korpus DESC, teknologi;

// name: core_skill
// Aturan 3 - Skill inti: frekuensi REQUIRES_SKILL mencapai ambang absolut DAN proporsi
// terhadap jumlah entri peran mencapai ambang relatif. Ambang dipilih di inference.py.
MATCH (r:JobRole {name: $role})-[q:REQUIRES_SKILL]->(s:Skill)
WITH r, s, q, toFloat(q.frequency) / r.frequency AS proporsi
WHERE q.frequency >= $min_frequency AND proporsi >= $min_share
RETURN s.name AS skill, q.frequency AS frekuensi, round(proporsi, 4) AS proporsi
ORDER BY frekuensi DESC, skill;

// name: complementary
// Aturan 4 - Skill/teknologi pelengkap: berasosiasi kuat (CO_OCCURS_WITH) dengan entitas yang
// dibutuhkan peran, tetapi entitas itu sendiri belum menjadi kebutuhan kuat peran tersebut.
// Skor = jumlah NPMI lima pemicu terkuat (persis yang ditampilkan di kolom karena), dengan
// NPMI = ln(lift) / ln(N / bobot), lift = bobot * N / (frek_x * frek_y) dan N = $total_entries.
// Bobot mentah memihak skill generik (hub); jumlah lift memihak entitas langka dari daftar tag
// panjang (efek AJAX); NPMI terbatas di [-1, 1], dan lima pemicu membatasi pengaruh keluasan.
MATCH (r:JobRole {name: $role})-[q:REQUIRES_SKILL|USES_TECH]->(x)
WHERE q.frequency >= $min_frequency
MATCH (x)-[c:CO_OCCURS_WITH]-(y)
WHERE (y:Skill OR y:Technology) AND c.weight >= $min_weight
OPTIONAL MATCH (r)-[q2:REQUIRES_SKILL|USES_TECH]->(y)
WITH y, c, x, q2
WHERE q2 IS NULL OR q2.frequency < $min_frequency
WITH y, x, log(toFloat(c.weight) * $total_entries / (x.frequency * y.frequency))
            / log(toFloat($total_entries) / c.weight) AS npmi
ORDER BY npmi DESC, x.name
WITH y, collect(npmi) AS nilai, collect(x.name) AS pemicu
RETURN y.name AS rekomendasi, labels(y)[0] AS jenis,
       round(reduce(s = 0.0, v IN nilai[..5] | s + v), 3) AS skor,
       size(pemicu) AS jumlah_pemicu, pemicu[..5] AS karena
ORDER BY skor DESC, rekomendasi
LIMIT $limit;

// name: top_skills
// Contoh proposal: sepuluh skill dengan frekuensi tertinggi pada suatu peran.
MATCH (r:JobRole {name: $role})-[q:REQUIRES_SKILL]->(s:Skill)
RETURN s.name AS skill, q.frequency AS frekuensi
ORDER BY frekuensi DESC, skill
LIMIT 10;

// name: complementary_technology
// Contoh proposal: teknologi pelengkap bagi teknologi tertentu.
MATCH (a:Technology {name: $technology})-[c:CO_OCCURS_WITH]-(b:Technology)
RETURN b.name AS teknologi_pelengkap, c.weight AS bobot
ORDER BY bobot DESC, teknologi_pelengkap
LIMIT 10;

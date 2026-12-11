// Kueri untuk screenshot Neo4j Browser / Bloom (bagian Maulana).
// Jalankan sesudah: rsbp import  lalu  rsbp network --write-neo4j
// (properti pagerank, betweenness, closeness, degree, community tersedia di node Skill/Technology).
// Tips Bloom: buat perspective dari label Skill & Technology, beri "rule-based styling"
// ukuran node = pagerank dan warna = community.

// S1. Rantai taksonomi contoh proposal: Laravel -> Backend Framework -> Backend -> Software Development
MATCH p = (:Technology {name: 'Laravel'})-[:ISA*]->(:Domain) RETURN p;

// S2. Skema lengkap satu peran: domain, skill inti, teknologi
MATCH (r:JobRole {name: 'Backend Developer'})-[q]->(x)
WHERE type(q) = 'REQUIRES_DOMAIN' OR q.frequency >= 26
RETURN r, q, x;

// S3. Inferensi teknologi implisit (jalur ISA*) untuk satu peran, dibatasi 25 jalur
MATCH (r:JobRole {name: 'Data Analyst'})-[:REQUIRES_DOMAIN]->(d:Domain)
MATCH p = (t:Technology)-[:ISA*1..]->(d)
RETURN r, d, p LIMIT 25;

// S4. Komunitas tertentu (ganti angka community sesuai tabel reports/network/communities_gabungan.csv)
MATCH (a)-[c:CO_OCCURS_WITH]-(b)
WHERE a.community = 0 AND b.community = 0 AND c.weight >= 20
RETURN a, c, b;

// S5. Jembatan antar komunitas: node betweenness tertinggi dan tetangga lintas komunitas
MATCH (a) WHERE a.betweenness IS NOT NULL
WITH a ORDER BY a.betweenness DESC LIMIT 5
MATCH (a)-[c:CO_OCCURS_WITH]-(b) WHERE b.community <> a.community AND c.weight >= 30
RETURN a, c, b;

// S6. Tabel sepuluh teratas per metrik (untuk dibandingkan dengan reports/network/top10_gabungan.csv)
MATCH (n) WHERE n.pagerank IS NOT NULL
RETURN labels(n)[0] AS jenis, n.name AS entitas, round(n.pagerank, 5) AS pagerank,
       round(n.betweenness, 5) AS betweenness, n.degree AS degree, n.community AS komunitas
ORDER BY pagerank DESC LIMIT 10;

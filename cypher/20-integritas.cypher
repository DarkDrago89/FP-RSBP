// Pemeriksaan keutuhan graf untuk Neo4j Browser (bagian Hisyam).
// Versi otomatis: .venv\Scripts\python.exe -m rsbp integrity  -> reports/neo4j/integrity.json
// Semua kueri seharusnya mengembalikan 0 (kecuali daftar jumlah per label/relasi).

// 1. Jumlah node per label dan relasi per tipe
MATCH (n) RETURN labels(n)[0] AS label, count(*) AS jumlah ORDER BY label;
MATCH ()-[r]->() RETURN type(r) AS relasi, count(*) AS jumlah ORDER BY relasi;

// 2. Simpul ganda (nama sama pada label sama)
MATCH (n) WITH labels(n)[0] AS label, n.name AS name, count(*) AS c WHERE c > 1
RETURN label, name, c;

// 3. Simpul tanpa relasi
MATCH (n) WHERE NOT (n)--() RETURN labels(n)[0] AS label, n.name AS name LIMIT 50;

// 4. Relasi di luar skema proposal
MATCH (a)-[r]->(b)
WITH type(r) AS t, labels(a)[0] AS asal, labels(b)[0] AS tujuan, count(*) AS c
WHERE NOT (
  (t = 'ISA' AND asal IN ['Technology', 'Domain'] AND tujuan = 'Domain') OR
  (t = 'PART_OF' AND asal = 'Skill' AND tujuan = 'Domain') OR
  (t = 'REQUIRES_DOMAIN' AND asal = 'JobRole' AND tujuan = 'Domain') OR
  (t = 'REQUIRES_SKILL' AND asal = 'JobRole' AND tujuan = 'Skill') OR
  (t = 'USES_TECH' AND asal IN ['JobRole', 'Skill'] AND tujuan = 'Technology') OR
  (t = 'CO_OCCURS_WITH' AND asal IN ['Skill', 'Technology'] AND tujuan IN ['Skill', 'Technology'])
)
RETURN t, asal, tujuan, c;

// 5. Siklus taksonomi ISA
MATCH p = (d:Domain)-[:ISA*1..10]->(d) RETURN [n IN nodes(p) | n.name] AS siklus LIMIT 10;

// 6. CO_OCCURS_WITH self-loop atau tersimpan dua arah
MATCH (a)-[r:CO_OCCURS_WITH]->(a) RETURN a.name, r.weight;
MATCH (a)-[:CO_OCCURS_WITH]->(b)-[:CO_OCCURS_WITH]->(a) WHERE elementId(a) < elementId(b)
RETURN a.name, b.name;

// 7. Teknologi yang tidak mencapai domain level 1 melalui ISA*
MATCH (t:Technology) WHERE NOT EXISTS { MATCH (t)-[:ISA*1..]->(d:Domain) WHERE d.level = 1 }
RETURN t.name;

SHOW CONSTRAINTS;

MATCH (n)
RETURN labels(n) AS labels, count(*) AS nodes
ORDER BY nodes DESC;

MATCH ()-[r]->()
RETURN type(r) AS relationship, count(*) AS edges
ORDER BY edges DESC;

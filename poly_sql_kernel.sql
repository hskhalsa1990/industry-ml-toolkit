WITH RECURSIVE n(k) AS (SELECT 0 UNION ALL SELECT k + 1 FROM n WHERE k < 20),
g AS (SELECT (a.k - 10) * 0.3 AS x, (b.k - 10) * 0.3 AS y FROM n a, n b ORDER BY a.k, b.k)
SELECT printf('%.1f,%.1f,%.4f', x, y, sin(sqrt(x * x + y * y))) FROM g;

-- Synthetic data only. SQLite-compatible example.
CREATE TABLE performance (
  rep TEXT,
  visits INTEGER,
  engagements INTEGER,
  sales INTEGER
);

INSERT INTO performance VALUES
  ('A', 2, 20, 12),
  ('B', 2, 15, 6),
  ('C', 1, 0, 0);

SELECT
  rep,
  visits,
  engagements,
  sales,
  ROUND(100.0 * sales / NULLIF(engagements, 0), 2) AS conversion_pct
FROM performance;

SELECT
  SUM(visits) AS visits,
  SUM(engagements) AS engagements,
  SUM(sales) AS sales,
  ROUND(100.0 * SUM(sales) / NULLIF(SUM(engagements), 0), 2) AS team_conversion_pct
FROM performance;

-- Chapter 10: Gold Objects and Data Quality
-- Section: Building gold objects > In a declarative pipeline

CREATE OR REFRESH STREAMING TABLE returns_bronze
AS SELECT * FROM STREAM read_files('/Volumes/retail/bronze/landing/returns', format => 'json');

CREATE OR REFRESH MATERIALIZED VIEW returns_by_reason
AS SELECT reason, count(*) AS returns FROM returns_bronze GROUP BY reason;

-- Chapter 10: Gold Objects and Data Quality
-- Section: Building gold objects > In Databricks SQL

CREATE OR REFRESH STREAMING TABLE retail.bronze.returns_st
AS SELECT * FROM STREAM read_files('/Volumes/retail/bronze/landing/returns', format => 'json');

-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Loading JSON files > read\_files for exploration

SELECT * FROM read_files('/Volumes/retail/bronze/landing/events', format => 'json');

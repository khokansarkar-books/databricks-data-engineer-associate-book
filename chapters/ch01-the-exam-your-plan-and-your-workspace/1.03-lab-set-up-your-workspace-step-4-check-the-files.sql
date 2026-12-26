-- Chapter 1: The Exam, Your Plan and Your Workspace
-- Section: Lab 1: Set up your workspace > Step 4: Check the files

%sql
SELECT 'customers' AS source, count(*) AS row_count
FROM read_files('/Volumes/retail/bronze/landing/customers', format => 'csv', header => true)
UNION ALL
SELECT 'orders', count(*)
FROM read_files('/Volumes/retail/bronze/landing/orders', format => 'csv', header => true)
UNION ALL
SELECT 'events', count(*)
FROM read_files('/Volumes/retail/bronze/landing/events', format => 'json');

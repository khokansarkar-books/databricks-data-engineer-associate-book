-- Chapter 8: From Bronze to Silver
-- Section: Standardizing types > Dates and timestamps

SELECT to_timestamp('08/01/2026 14:03', 'dd/MM/yyyy HH:mm') AS ts,
       to_date('20260108', 'yyyyMMdd')                     AS d;

-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Working with nested data > JSON strings: path syntax and from\_json

SELECT from_json(raw,
  'event_id STRING, device STRUCT<type STRING, os STRING>,
   items ARRAY<STRUCT<product_id STRING, quantity INT>>') AS event
FROM events_raw;

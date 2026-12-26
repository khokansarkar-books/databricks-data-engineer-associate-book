-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Working with nested data > JSON strings: path syntax and from\_json

SELECT raw:device.type     AS device_type,
       raw:items[0].quantity::INT AS first_quantity
FROM events_raw;

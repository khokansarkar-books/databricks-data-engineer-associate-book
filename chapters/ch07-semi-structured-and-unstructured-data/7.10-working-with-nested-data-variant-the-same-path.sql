-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Working with nested data > VARIANT: the same path syntax, then cast

SELECT raw:device.type::STRING     AS device_type,
       raw:items[0].quantity::INT  AS first_quantity
FROM events_variant;

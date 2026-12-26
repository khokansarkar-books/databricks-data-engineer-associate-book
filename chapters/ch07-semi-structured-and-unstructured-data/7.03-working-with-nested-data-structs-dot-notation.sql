-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Working with nested data > Structs: dot notation

SELECT event_id, device.type AS device_type FROM events;

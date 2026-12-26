-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Working with nested data > Arrays: index, size and explode

SELECT e.event_id, item.product_id, item.quantity
FROM events AS e
LATERAL VIEW explode_outer(e.items) AS item;

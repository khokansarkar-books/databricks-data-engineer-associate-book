-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Working with nested data > Arrays: index, size and explode

SELECT items[0].product_id AS first_product,
       size(items)          AS item_count
FROM events;

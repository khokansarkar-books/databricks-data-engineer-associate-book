-- Chapter 10: Gold Objects and Data Quality
-- Section: Lab 10: Publish daily sales and check quality > Part B: A pipeline with three expectations

CREATE OR REFRESH STREAMING TABLE returns_bronze
AS SELECT * FROM STREAM read_files('/Volumes/retail/bronze/landing/returns', format => 'json');

CREATE OR REFRESH MATERIALIZED VIEW returns_by_reason
AS SELECT reason, count(*) AS returns FROM returns_bronze GROUP BY reason;

CREATE OR REFRESH MATERIALIZED VIEW orders_checked (
  CONSTRAINT valid_order_id    EXPECT (order_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  CONSTRAINT positive_quantity EXPECT (quantity > 0)         ON VIOLATION DROP ROW,
  CONSTRAINT has_amount        EXPECT (order_amount IS NOT NULL)
)
AS SELECT * FROM retail.silver.orders;

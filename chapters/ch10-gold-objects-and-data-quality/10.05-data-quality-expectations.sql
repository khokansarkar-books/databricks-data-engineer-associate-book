-- Chapter 10: Gold Objects and Data Quality
-- Section: Data quality > Expectations

CREATE OR REFRESH MATERIALIZED VIEW orders_checked (
  CONSTRAINT valid_order_id    EXPECT (order_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  CONSTRAINT positive_quantity EXPECT (quantity > 0)         ON VIOLATION DROP ROW,
  CONSTRAINT has_amount        EXPECT (order_amount IS NOT NULL)
)
AS SELECT * FROM retail.silver.orders;

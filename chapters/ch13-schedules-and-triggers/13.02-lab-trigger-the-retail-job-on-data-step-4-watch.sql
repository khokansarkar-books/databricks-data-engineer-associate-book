-- Chapter 13: Schedules and Triggers
-- Section: Lab 13: Trigger the retail job on data > Step 4: Watch the trigger fire

%sql
SELECT count(*) AS orders, max(order_date) AS last_day FROM retail.silver.orders;
SELECT count(*) AS days FROM retail.gold.report_east;

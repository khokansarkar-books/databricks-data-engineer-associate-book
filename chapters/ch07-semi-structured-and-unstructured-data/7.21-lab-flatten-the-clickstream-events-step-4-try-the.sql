-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Lab 7: Flatten the clickstream events > Step 4: Try the VARIANT route (optional)

%sql
SELECT raw:device.type::STRING AS device_type, count(*) AS events
FROM retail.bronze.events_variant
GROUP BY 1;

-- Chapter 7: Semi-Structured and Unstructured Data
-- Section: Lab 7: Flatten the clickstream events > Step 1: Load the events into bronze with typed structs

%sql
SELECT count(*) FROM retail.bronze.events;
DESCRIBE TABLE retail.bronze.events;

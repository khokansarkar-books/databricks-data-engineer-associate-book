-- Chapter 1: The Exam, Your Plan and Your Workspace
-- Section: Lab 1: Set up your workspace > Step 2: Create a home for the data

%sql
CREATE CATALOG IF NOT EXISTS retail;
CREATE SCHEMA IF NOT EXISTS retail.bronze;
CREATE VOLUME IF NOT EXISTS retail.bronze.landing;

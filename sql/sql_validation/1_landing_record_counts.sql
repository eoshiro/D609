--REVIEW LANDING TABLE COUNTS
--Purpose: Get Row Counts for the Customer, Accelerometer and Step Trainer from Landing Tables

--Customer Landing Table Counts
SELECT 'customer_landing' AS table_name, COUNT(*) AS record_count
FROM customer_landing

UNION ALL

--Accelerometer Landing Table Counts
SELECT 'accelerometer_landing', COUNT(*)
FROM accelerometer_landing

UNION ALL

--Step Trainer Landing Table Counts
SELECT 'step_trainer_landing', COUNT(*)
FROM step_trainer_landing;

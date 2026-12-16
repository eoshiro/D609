--REVIEW TRUSTED TABLE COUNTS
--Purpose: Get Row Counts for the Customer, Accelerometer and Step Trainer from Trusted Tables

SELECT 'customer_trusted' AS table_name,
	COUNT(*) AS total_records
FROM d609_db.customer_trusted

UNION ALL

SELECT 'accelerometer_trusted' AS table_name,
	COUNT(*) AS total_records
FROM d609_db.accelerometer_trusted

UNION ALL

SELECT 'step_trainer_trusted' AS table_name,
	COUNT(*) AS total_records
FROM d609_db.step_trainer_trusted ;
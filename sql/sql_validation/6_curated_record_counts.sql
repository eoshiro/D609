--REVIEW CURATED TABLE COUNTS
--Purpose: Get Row Counts for the Customer, Machine Learning and Step Trainer from Curated Tables

SELECT 'customer_curated' AS table_name,
	COUNT(*) AS total_records
FROM d609_db.customer_curated

UNION ALL

SELECT 'step_trainer_curated' AS table_name,
	COUNT(*) AS total_records
FROM d609_db.step_trainer_curated 

UNION ALL

SELECT 'machine_learning_curated' AS table_name,
	COUNT(*) AS total_records
FROM d609_db.machine_learning_curated ;




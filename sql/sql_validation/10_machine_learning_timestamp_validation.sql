--MACHINE LEARNING TIMESTAMP VALIDATION
--Purpose: Verify Step Trainer and Accelerometer Timestamps match

SELECT 
COUNT(*) AS non_matching_timestamps
FROM d609_db.machine_learning_curated
WHERE right_sensorreadingtime <> timestamp;


--Purpose: Check for missing Timestamps

SELECT
COUNT(*) as missing_timestamps
FROM d609_db.machine_learning_curated
WHERE right_sensorreadingtime IS NULL
OR timestamp IS NULL;


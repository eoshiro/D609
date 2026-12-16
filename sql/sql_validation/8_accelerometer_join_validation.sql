--ACCELEROMTER JOIN VALIDATION
--Purpose: Validate that the accelerometer trusted table contains just accelerometer records with customers in customer trusted, using email join

SELECT
COUNT(*) AS total_records,
COUNT(DISTINCT user) AS distinct_users
FROM d609_db.accelerometer_trusted ;


--Purpose: Check for unmatched customer emails

SELECT COUNT(*) AS unmatched_records
FROM d609_db.accelerometer_trusted a
LEFT JOIN d609_db.customer_trusted c ON a.user = c.email
WHERE c.email IS NULL ;


--Purpose: Check for null users

SELECT COUNT(*) AS null_users
FROM d609_db.accelerometer_trusted 
WHERE user IS NULL ;
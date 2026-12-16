--SCHEMA REVIEW
--Purpose: Review column Names and DataTypes for the customer, acceleromter and step trainer landing tables

SELECT
	table_name,
	column_name,
	data_type
FROM INFORMATION_SCHEMA.columns
WHERE TABLE_SCHEMA = 'd609_db' AND TABLE_NAME in ('customer_landing','accelerometer_landing', 'step_trainer_landing')
ORDER BY
	TABLE_NAME
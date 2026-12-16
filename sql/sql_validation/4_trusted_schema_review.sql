--SCHEMA REVIEW
--Purpose: Review column Names and DataTypes for the customer, acceleromter and step trainer trusted tables

SELECT
	table_name,
	column_name,
	data_type
FROM INFORMATION_SCHEMA.columns
WHERE TABLE_SCHEMA = 'd609_db' AND TABLE_NAME in ('customer_trusted','accelerometer_trusted', 'step_trainer_trusted')
ORDER BY
	TABLE_NAME
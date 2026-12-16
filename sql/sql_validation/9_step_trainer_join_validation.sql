--VALIDATE STEP TRAINER JOIN 
--Purpose: Check for Step Trainer Trusted records without a matching customer

SELECT COUNT(*) AS unmatched FROM d609_db.step_trainer_trusted s
LEFT JOIN d609_db.customer_curated c ON s.right_serialnumber = c.serialnumber
WHERE c.serialnumber IS NULL;

--Purpose: Check for Null Step Trainer Serial Numbers 

SELECT COUNT(*) AS null_serial FROM d609_db.step_trainer_trusted 
WHERE right_serialnumber IS NULL;
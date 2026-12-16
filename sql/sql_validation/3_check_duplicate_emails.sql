--DUPLICATE EMAIL ADDRESS CHECKER
--Purpose: Verify that no emails occur more than once

SELECT 
email, 
COUNT(*) AS record_count
FROM d609_db.customer_landing
GROUP BY email
HAVING COUNT(*) > 1 ;



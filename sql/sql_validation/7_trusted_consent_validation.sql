--VALIDATE NO MISSING sharewithresearchasofdate
--Purpose: Ensure that no customer_trusted record contains mising sharewithresearchasofdate value(s)

SELECT 
	COUNT(*) AS total_records,
	COUNT(sharewithresearchasofdate),
	COUNT(*) - COUNT(sharewithresearchasofdate) AS records_missing_consent
FROM d609_db.customer_trusted ;




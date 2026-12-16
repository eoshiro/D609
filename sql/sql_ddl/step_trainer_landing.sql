--STEP TRAINER LANDING TABLE SCHEMA
--Purpose: Define the step trainer landing table schema and datatypes


--Purpose: Create external table that references data in S3
--Source: https://docs.aws.amazon.com/athena/latest/ug/create-table.html

CREATE EXTERNAL TABLE IF NOT EXISTS step_trainer_landing (

distancefromobject INT,
serialnumber STRING,
sensorreadingtime BIGINT
)

--Purpose: Identify json SerDe that interprets JSON in S3
--Source: https://docs.aws.amazon.com/athena/latest/ug/openx-json-serde.html
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'


--Purpose: Specifies S3 location for JSON source file
--Source: https://docs.aws.amazon.com/athena/latest/ug/create-table.html
LOCATION 's3://d609-bucket/step_trainer/landing/';


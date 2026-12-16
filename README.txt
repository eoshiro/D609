# README

1.  Project Overview

The project takes raw JSON customer, accelerometer, and step trainer datasets from a company called STEDI and uses AWS to prepare the data for machine learning analysis.

2. Architecture and AWS Environment

The project uses the following AWS services:

# Amazon S3
This service is used for data storage.

# AWS Glue
This service is used for executing ETL workflows.

# Glue Data Catalog
This service is used to maintain databases and table schemas.

# Amazon Athena
This service is used to use SQL queries to validate data.

# Amazon CloudWatch
This service stores execution logs.


3. Data Sources and Processing Workflows

The project uses three original JSON files containing the following datasets, file counts and initial record numbers:

# customer
1 file and 956 initial records

# accelerometer
9 files and 81,273 initial records

# step trainer
3 files and 28,680 initial records


4. AWS Glue Jobs and Data Catalog

Six AWS glue ETL jobs implemented the following jobs to create output datasets:

# customer_landing_to_trusted
created output table: customer_trusted

# accelerometer_landing_to_trusted
created output table: accelerometer_trusted

# step_trainer_trusted
created output table: step_trainer_trusted

# customer_trusted_to_curated
created output table: customer_curated 

# step_trainer_curated
created output table: step_trainer_curated

# machine_learning_curated
created output table: machine_learning_curated

5. Data Validation and Results

Amazon Athena validates schemas, record counts, consents, duplicate emails, joins and timestamps. The six glue ETL jobs created the following six datasets that contained the following records:

# customer_trusted
Record Count: 482

# accelerometer_trusted
Record Count: 40,981

# step_trainer_trusted
Record Count: 14,460

# customer_curated
Record Count: 482

# step_trainer_curated
Record Count: 14,460

# machine_learing_curated
Record Count: 43,681


6. Execution Instructions and Conclusion

The Glue jobs executed in AWS. The project contains supporting Python scripts, SQL scripts, logs, and evidence screenshots. The following section breaks down the folder and file structure for the project.

7. Project Folder Structure 

File and folder structure listed below:

#   .gitignore
#   folder_structure.txt
#   
+---data
#   +---accelerometer
#   #   +---landing
#   #           accelerometer-1691348231445.json
#   #           accelerometer-1691348231495.json
#   #           accelerometer-1691348231576.json
#   #           accelerometer-1691348231724.json
#   #           accelerometer-1691348231810.json
#   #           accelerometer-1691348231881.json
#   #           accelerometer-1691348231931.json
#   #           accelerometer-1691348231983.json
#   #           accelerometer-1691348232031.json
#   #           
#   +---customer
#   #   +---landing
#   #           customer-1691348231425.json
#   #           
#   +---step_trainer
#       +---landing
#               step_trainer-1691348232038.json
#               step_trainer-1691348232085.json
#               step_trainer-1691348232132.json
#               
+---glue_catalog_table_screenshots
#       1_landing_tables.pdf
#       2_trusted_tables.pdf
#       3_curated_tables.pdf
#       catalog_tables.png
#       
+---glue_job_runs_screenshots
#       1_customer_landing_to_trusted.png
#       2_accelerometer_landing_to_trusted.png
#       3_step_trainer_trusted.png
#       4_customer_trusted_to_curated.png
#       5_step_trainer_curated.png
#       6_machine_learning_curated.png
#       
+---glue_job_screenshots
#       10_machine_learning_curated.png
#       1_customer_landing_to_trusted.png
#       2_customer_landing_to_trusted.png
#       3_accelerometer_landing_to_trusted.png
#       4_accelerometer_landing_to_trusted.png
#       5_step_trainer_trusted.png
#       6_step_trainer_trusted.png
#       7_customer_trusted_to_curated.png
#       8_customer_trusted_to_curated.png
#       9_machine_learning_curated.png
#       
+---logs
#       accelerometer_landing_to_trusted_execution_log.csv
#       customer_landing_to_trusted_execution_log.csv
#       customer_trusted_to_curated_execution_log.csv
#       machine_learning_curated_execution_log.csv
#       step_trainer_curated_execution_log.csv
#       step_trainer_trusted_execution_log.csv
#       
+---scripts
#       accelerometer_landing_to_trusted.py
#       customer_landing_to_trusted.py
#       customer_trusted_to_curated.py
#       machine_learning_curated.py
#       step_trainer_curated.py
#       step_trainer_trusted.py
#       
+---sql
    +---sql_ddl
    #       accelerometer_landing.sql
    #       customer_landing.sql
    #       step_trainer_landing.sql
    #       
    +---sql_validation
    #       10_curated_schema_review.sql
    #       10_machine_learning_timestamp_validation.sql
    #       11_curated_schema_review.sql
    #       1_landing_record_counts.sql
    #       2_schema_review.sql
    #       3_check_duplicate_emails.sql
    #       4_trusted_schema_review.sql
    #       5_trusted_record_counts.sql
    #       6_curated_record_counts.sql
    #       7_trusted_consent_validation.sql
    #       8_accelerometer_join_validation.sql
    #       9_step_trainer_join_validation.sql
    #       
    +---sql_validation_screenshots
            10_machine_learning_timestamp_validation.pdf
            11_curated_schema_review.png
            1_landing_record_counts.png
            2_schema_review.png
            3_check_duplicate_emails.png
            4_trusted_schema_review.png
            5_trusted_record_counts.png
            6_curated_record_counts.png
            7_trusted_consent_validation.png
            8_accelerometer_join_validation.pdf
            9_step_trainer_join_validation.pdf
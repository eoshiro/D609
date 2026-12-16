import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue import DynamicFrame

def sparkSqlQuery(glueContext, query, mapping, transformation_ctx) -> DynamicFrame:
    for alias, frame in mapping.items():
        frame.toDF().createOrReplaceTempView(alias)
    result = spark.sql(query)
    return DynamicFrame.fromDF(result, glueContext, transformation_ctx)
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Script generated for node accelerometer_trusted
accelerometer_trusted_node1797327825097 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="accelerometer_trusted", transformation_ctx="accelerometer_trusted_node1797327825097")

# Script generated for node step_trainer_trusted
step_trainer_trusted_node1797327824017 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="step_trainer_trusted", transformation_ctx="step_trainer_trusted_node1797327824017")

# Script generated for node SQL Query
SqlQuery3643 = '''
SELECT
    s.customername,
    s.email,
    s.phone,
    s.birthday,
    s.serialnumber,
    s.registrationdate,
    s.lastupdatedate,
    s.sharewithresearchasofdate,
    s.right_sensorreadingtime,
    s.right_distancefromobject,
    a.x,
    a.y,
    a.z,
    a.user,
    a.timestamp
FROM step_trainer_trusted s
INNER JOIN accelerometer_trusted a
    ON s.right_sensorreadingtime = a.timestamp
'''
SQLQuery_node1797327939057 = sparkSqlQuery(glueContext, query = SqlQuery3643, mapping = {"step_trainer_trusted":step_trainer_trusted_node1797327824017, "accelerometer_trusted":accelerometer_trusted_node1797327825097}, transformation_ctx = "SQLQuery_node1797327939057")

# Script generated for node Amazon S3
AmazonS3_node1797328151848 = glueContext.getSink(path="s3://d609-bucket/machine_learning/curated/", connection_type="s3", updateBehavior="UPDATE_IN_DATABASE", partitionKeys=[], enableUpdateCatalog=True, transformation_ctx="AmazonS3_node1797328151848")
AmazonS3_node1797328151848.setCatalogInfo(catalogDatabase="d609_db",catalogTableName="machine_learning_curated")
AmazonS3_node1797328151848.setFormat("json")
AmazonS3_node1797328151848.writeFrame(SQLQuery_node1797327939057)
job.commit()
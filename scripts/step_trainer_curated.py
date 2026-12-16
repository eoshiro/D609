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

# Script generated for node step_trainer_trusted
step_trainer_trusted_node1797327000744 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="step_trainer_trusted", transformation_ctx="step_trainer_trusted_node1797327000744")

# Script generated for node SQL Query
SqlQuery3547 = '''
SELECT customername, email, phone, birthday, serialnumber, registrationdate, lastupdatedate, sharewithresearchasofdate, right_sensorreadingtime, right_distancefromobject
FROM myDataSource
WHERE sharewithresearchasofdate IS NOT NULL
'''
SQLQuery_node1797327230857 = sparkSqlQuery(glueContext, query = SqlQuery3547, mapping = {"myDataSource":step_trainer_trusted_node1797327000744}, transformation_ctx = "SQLQuery_node1797327230857")

# Script generated for node Amazon S3
AmazonS3_node1797327300982 = glueContext.getSink(path="s3://d609-bucket/step_trainer/curated/", connection_type="s3", updateBehavior="UPDATE_IN_DATABASE", partitionKeys=[], enableUpdateCatalog=True, transformation_ctx="AmazonS3_node1797327300982")
AmazonS3_node1797327300982.setCatalogInfo(catalogDatabase="d609_db",catalogTableName="step_trainer_curated")
AmazonS3_node1797327300982.setFormat("json")
AmazonS3_node1797327300982.writeFrame(SQLQuery_node1797327230857)
job.commit()
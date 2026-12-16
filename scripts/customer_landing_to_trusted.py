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

# Script generated for node Amazon S3
AmazonS3_node1797313528115 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="customer_landing", transformation_ctx="AmazonS3_node1797313528115")

# Script generated for node SQL Query
SqlQuery3516 = '''
SELECT *
FROM myDataSource
WHERE sharewithresearchasofdate IS NOT NULL
'''
SQLQuery_node1797313783136 = sparkSqlQuery(glueContext, query = SqlQuery3516, mapping = {"myDataSource":AmazonS3_node1797313528115}, transformation_ctx = "SQLQuery_node1797313783136")

# Script generated for node Amazon S3
AmazonS3_node1797313980591 = glueContext.getSink(path="s3://d609-bucket/customer/trusted/", connection_type="s3", updateBehavior="UPDATE_IN_DATABASE", partitionKeys=[], enableUpdateCatalog=True, transformation_ctx="AmazonS3_node1797313980591")
AmazonS3_node1797313980591.setCatalogInfo(catalogDatabase="d609_db",catalogTableName="customer_trusted")
AmazonS3_node1797313980591.setFormat("json")
AmazonS3_node1797313980591.writeFrame(SQLQuery_node1797313783136)
job.commit()
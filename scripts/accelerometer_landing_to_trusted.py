import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsgluedq.transforms import EvaluateDataQuality

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Default ruleset used by all target nodes with data quality enabled
DEFAULT_DATA_QUALITY_RULESET = """
    Rules = [
        ColumnCount > 0
    ]
"""

# Script generated for node - accelerometer_landing
accelerometer_landing_node1797315087134 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="accelerometer_landing", transformation_ctx="accelerometer_landing_node1797315087134")

# Script generated for node customer_trusted
customer_trusted_node1797315120580 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="customer_trusted", transformation_ctx="customer_trusted_node1797315120580")

# Script generated for node Join
Join_node1797315165875 = Join.apply(frame1=customer_trusted_node1797315120580, frame2=accelerometer_landing_node1797315087134, keys1=["email"], keys2=["user"], transformation_ctx="Join_node1797315165875")

# Script generated for node Select Fields
SelectFields_node1797315289242 = SelectFields.apply(frame=Join_node1797315165875, paths=["x", "y", "z", "user", "timestamp"], transformation_ctx="SelectFields_node1797315289242")

# Script generated for node Amazon S3
EvaluateDataQuality().process_rows(frame=SelectFields_node1797315289242, ruleset=DEFAULT_DATA_QUALITY_RULESET, publishing_options={"dataQualityEvaluationContext": "EvaluateDataQuality_node1797315012268", "enableDataQualityResultsPublishing": True}, additional_options={"dataQualityResultsPublishing.strategy": "BEST_EFFORT", "observations.scope": "ALL"})
AmazonS3_node1797315348207 = glueContext.getSink(path="s3://d609-bucket/accelerometer/trusted/", connection_type="s3", updateBehavior="UPDATE_IN_DATABASE", partitionKeys=[], enableUpdateCatalog=True, transformation_ctx="AmazonS3_node1797315348207")
AmazonS3_node1797315348207.setCatalogInfo(catalogDatabase="d609_db",catalogTableName="accelerometer_trusted")
AmazonS3_node1797315348207.setFormat("json")
AmazonS3_node1797315348207.writeFrame(SelectFields_node1797315289242)
job.commit()
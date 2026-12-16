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

# Script generated for node step_trainer_landing
step_trainer_landing_node1797322879668 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="step_trainer_landing", transformation_ctx="step_trainer_landing_node1797322879668")

# Script generated for node customer_curated
customer_curated_node1797322878165 = glueContext.create_dynamic_frame.from_catalog(database="d609_db", table_name="customer_curated", transformation_ctx="customer_curated_node1797322878165")

# Script generated for node Renamed keys for Join
RenamedkeysforJoin_node1797322959925 = ApplyMapping.apply(frame=step_trainer_landing_node1797322879668, mappings=[("sensorreadingtime", "long", "right_sensorreadingtime", "long"), ("serialnumber", "string", "right_serialnumber", "string"), ("distancefromobject", "int", "right_distancefromobject", "int")], transformation_ctx="RenamedkeysforJoin_node1797322959925")

# Script generated for node Join
Join_node1797322910363 = Join.apply(frame1=customer_curated_node1797322878165, frame2=RenamedkeysforJoin_node1797322959925, keys1=["serialnumber"], keys2=["right_serialnumber"], transformation_ctx="Join_node1797322910363")

# Script generated for node Amazon S3
EvaluateDataQuality().process_rows(frame=Join_node1797322910363, ruleset=DEFAULT_DATA_QUALITY_RULESET, publishing_options={"dataQualityEvaluationContext": "EvaluateDataQuality_node1797321514417", "enableDataQualityResultsPublishing": True}, additional_options={"dataQualityResultsPublishing.strategy": "BEST_EFFORT", "observations.scope": "ALL"})
AmazonS3_node1797322980676 = glueContext.getSink(path="s3://d609-bucket/step_trainer/trusted/", connection_type="s3", updateBehavior="UPDATE_IN_DATABASE", partitionKeys=[], enableUpdateCatalog=True, transformation_ctx="AmazonS3_node1797322980676")
AmazonS3_node1797322980676.setCatalogInfo(catalogDatabase="d609_db",catalogTableName="step_trainer_trusted")
AmazonS3_node1797322980676.setFormat("json")
AmazonS3_node1797322980676.writeFrame(Join_node1797322910363)
job.commit()
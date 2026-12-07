import os
import sys
from pyspark.sql.functions import col

from pyspark.sql.functions import when
python_path = sys.executable
 
print("Python used by script:", python_path)
 
os.environ["PYSPARK_PYTHON"] = python_path
os.environ["PYSPARK_DRIVER_PYTHON"] = python_path


from pyspark.sql import SparkSession;
from pyspark.sql.functions import(
    col,sum,avg,max,min,count,when,round,to_date,row_number,desc,asc,max_by,min_by
)

from pyspark.sql.types import (
    StructType,StructField,IntegerType,StringType,DoubleType)

spark = (
    SparkSession.builder
    .appName("Enterprise Employee Analytics")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")
print("pyspark Started")


schema=StructType([
    StructField("employee_id",IntegerType(),True),
    StructField("employee_name",StringType(),True),
    StructField("department",StringType(),True),
    StructField("city",StringType(),True),
    StructField("salary",IntegerType(),True),
    StructField("experience",IntegerType(),True)])

employee_df=spark.read.csv(
    "employee_analysis.csv",
    header=True,
    schema=schema,
    mode="FAILFAST"
)
employee_df.show()
print("Pyspark Started")

employee_df.filter(
    col("department")=="IT"
).show()

employee_df.filter(
    col("salary")>50000
).show()

employee_df.agg(avg("salary")).show()

employee_df.select("employee_name","salary").agg(
    max_by("employee_name","salary").alias("employee_name"),
    max("salary").alias("salary")
    ).show()

employee_df.groupBy("department") .agg(count("employee_id")) .show()

employee_df.orderBy("salary", ascending=False).show()
employee_df.toPandas().to_csv(
    "employees.csv",
    index=False
)
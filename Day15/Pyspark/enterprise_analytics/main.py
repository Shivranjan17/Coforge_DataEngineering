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
    StructType,StructField,IntegerType,StringType,DoubleType
)
from pyspark.sql.window import Window

spark = (
    SparkSession.builder
    .appName("Enterprise Employee Analytics")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")
print("pyspark Started")


#Operation 2:Read employee CSV
schema=StructType([
    StructField("employee_id",IntegerType(),True),
    StructField("employee_name",StringType(),True),
    StructField("gender",StringType(),True),
    StructField("age",IntegerType(),True),
    StructField("department",StringType(),True),
    StructField("designation",StringType(),True),
    StructField("city",StringType(),True),
    StructField("salary",IntegerType(),True),
    StructField("experience",DoubleType(),True),
    StructField("joining_date",StringType(),True),
    StructField("performance_rating",DoubleType(),True),
    StructField("employment_status",StringType(),True)
])


employee_df=spark.read.csv(
    "employee_enterprise.csv",
    header=True,
    schema=schema,
    mode="FAILFAST"
)

employee_df=employee_df.withColumn(
    "joining_date",
    to_date(col("joining_date"),"yyyy-MM-dd")
)

#Operation 3 Display schema
print("\nOperration 3 :Employee Schema")
employee_df.printSchema()

#Operation 4 Display first 10 records
employee_df.show(10,truncate=False)


#Data Extraction
print(employee_df.count())

employee_df["employee_name","department","salary"].show()

employee_df.filter(
    col("department")=="IT"
).show()


employee_df.filter(
    col("salary")>80000
).show()


employee_df.filter(
    col("experience")>5
).show()


#Data Transformation

employee_df=employee_df.withColumn(
    "annual_salary",
    col("salary")*12
)


employee_df.select("employee_name","salary","annual_salary").show()

employee_df=employee_df.withColumn(
    "bonus",
    when(
        col("salary")>80000,
        col("salary")*0.15
    ).when(
        col("salary")>=60000,
        col("salary")*0.10
    ).otherwise(
        col("salary")*0.05
    )
)
employee_df.select("employee_name","salary","bonus").show()


employee_df=employee_df.withColumn(
    "salary_grade",
    when(col("salary")>100000,"A")
    .when(col("salary")>100000,"A")
    .when(col("salary")>100000,"A")
    .otherwise("D")
)

employee_df["employee_name","salary","salary_grade"].show()


#Sorting
employee_df.orderBy(
    col("salary").desc()
).show()

employee_df.orderBy(
    col("experience").asc()
).show()



#Aggregation
employee_df.agg(
    max("salary").alias("maximum_salary"),
    min("salary").alias("minimum_salary"),
    round(avg("salary"),2).alias("average_salary"),
    sum("salary").alias("totaal_salary")
).show()


#Departmet wise count
employee_df.groupBy(
    "department").agg(
        count("employee_id").alias("employee_count")
    ).orderBy("department").show()


employee_df.groupBy(
    "department"
).agg(
    round(
        avg("salary"),2
    ).alias("departmentwiseaveragesalary")
).orderBy("department").show()


#Highest Paid employee
highest_paid_df = employee_df.groupBy("department").agg(
    max_by("employee_id","salary").alias("employee_id"),
    max_by("employee_name","salary").alias("employee_name"),
    max("salary").alias("salary")
    )
highest_paid_df.orderBy("department").filter(col("salary")>160000).show()



#Lowest paid employee by department 

lowest_paid_df = employee_df.groupBy("department").agg(
    min_by("employee_id","salary").alias("employee_id"),
    min_by("employee_name","salary").alias("employee_name"),
    min("salary").alias("salary")
    )
lowest_paid_df.orderBy("department").show()




employee_df=employee_df.withColumn(
    "salary_grade",
    when(col("salary")>100000,"A")
    .when(col("salary")>100000,"A")
    .when(col("salary")>100000,"A")
    .otherwise("D")
)

employee_df["employee_name","salary","salary_grade"].filter(col("salary_grade")=="A").show()

# performace rating >4 exp>5 salary>500000

employee_df.filter(
    (col("salary") > 70000) &
    (col("experience") > 5) &
    (col("performance_rating") > 4)
).show(5)


#Save Transformned dataframe 
# employee_df.coalesce(1).write\
# .mode("overwrite")\
# .option("header",True)\
# .csv("output/transformed_employees")

employee_df.toPandas().to_csv(
    "transformed_employees.csv",
    index=False
)
print("Employee data exported successfully")
import os
import sys
from pyspark.sql.functions import col

from pyspark.sql.functions import when
python_path = sys.executable
 
print("Python used by script:", python_path)
 
os.environ["PYSPARK_PYTHON"] = python_path
os.environ["PYSPARK_DRIVER_PYTHON"] = python_path


from pyspark.sql import SparkSession

spark =(
    SparkSession.builder
    .appName("Employee Analysis")
    .master("local[*]")
    .getOrCreate()
)

print("Spark application started successfully")
#spark.stop()


employee_data=[
    (101,"Shreyansh","IT",50000,"Noida"),
    (102,"Prince","HR",50000,"Bihar"),
    (103,"Sahil","IT",60000,"Pune"),
    (104,"Hitesh","Finance",45000,"Noida"),
    (105,"Pranjali","Sales",60000,"Delhi"),
    (106,"Akash","IT",40000,"Noida"),
    (107,"Shivranjan","HR",55000,"Mumbai"),
]


columns=[
    "employee_id",
    "employee_name",
    "department",
    "salary",
    "city"
]

employee_df=spark.createDataFrame(
    employee_data,
    columns
)
employee_df.show()


employee_df.select(
    "employee_name",
    "department",
    "salary"
).show()

employee_df.show()
employee_df.show(3)
employee_df.show(truncate=False)
employee_df.show(1)
first_employee=employee_df.first()
print(first_employee)
employee_df.limit(1).show()


print(first_employee["employee_name"])
print(first_employee["department"])
print(first_employee["salary"])

#employee_df.select(F.sum("salary")).show()

employee_df.select(
    col("employee_name"),
    col("salary")
).show()



employee_df.filter(
    col("department")=="IT"
).show()

employee_df.where(
    col("department")=="IT"
).show()


employee_df.filter(
    col("salary")>45000
).show()

employee_df.filter(
    (col("department")=="IT") &
    (col("salary")>50000)
).show()


employee_df.filter(
    ((col("department")=="IT")|(col("department")=="Finance")) &
    ((col("city")=="Noida") | (col("city")=="Pune"))
).show()


employee_df=employee_df.withColumn(
    "annual_salary",col("salary")*12
)
employee_df.show()


employee_df=employee_df.withColumn(
    "bonus",
    col("salary")*0.10
)
employee_df.show()

employee_df=employee_df.withColumn(
    "salary_category",
    when(col("salary")>=50000,"High")
    .otherwise("Standard")
)
employee_df.show()
spark.stop()
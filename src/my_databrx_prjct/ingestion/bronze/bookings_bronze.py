# Databricks notebook source

from my_databrx_prjct.ingestion.bronze.bookings_data import raw_data, schema

catalog = dbutils.widgets.get("catalog")  # noqa: F821
bronze_schema = dbutils.widgets.get("bronze_schema")  # noqa: F821

table_name = f"{catalog}.{bronze_schema}.bookings_bronze"

# Create raw DataFrame
raw_df = spark.createDataFrame(raw_data, schema)  # noqa: F821

print(f"Raw records: {raw_df.count()}")

# Write data to Bronze table
raw_df.write.mode("overwrite").saveAsTable(table_name)

# Verify Bronze table
bronze_df = spark.table(table_name)  # noqa: F821

raw_count = raw_df.count()
bronze_count = bronze_df.count()

print(f"Raw records:    {raw_count}")
print(f"Bronze records: {bronze_count}")

if bronze_count == raw_count:
    print("Bronze table written successfully.")
else:
    raise RuntimeError("Bronze record count does not match raw record count.")

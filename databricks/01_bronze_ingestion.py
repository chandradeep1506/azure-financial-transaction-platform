# Databricks notebook source
# MAGIC %md
# MAGIC # 01 - Bronze ingestion
# MAGIC Upload synthetic CSVs to a Unity Catalog Volume before running.

# COMMAND ----------
catalog = "workspace"  # change for your workspace
volume = f"/Volumes/{catalog}/landing/financial"
transactions_path = f"{volume}/transactions.csv"
settlements_path = f"{volume}/settlements.csv"
run_id = "manual-financial-001"

# COMMAND ----------
from pyspark.sql import functions as F

transactions = (spark.read.option("header", True).option("mode", "PERMISSIVE")
    .csv(transactions_path)
    .withColumn("_source_file", F.input_file_name())
    .withColumn("_ingested_at_utc", F.current_timestamp())
    .withColumn("_pipeline_run_id", F.lit(run_id)))
settlements = (spark.read.option("header", True).csv(settlements_path)
    .withColumn("_source_file", F.input_file_name())
    .withColumn("_ingested_at_utc", F.current_timestamp())
    .withColumn("_pipeline_run_id", F.lit(run_id)))

transactions.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.bronze.transactions_raw")
settlements.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.bronze.settlements_raw")

print("Transaction rows:", transactions.count())
print("Settlement rows:", settlements.count())

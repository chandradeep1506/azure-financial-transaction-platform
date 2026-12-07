# Databricks notebook source
# MAGIC %md
# MAGIC # 03 - Gold financial data products

# COMMAND ----------
from pyspark.sql import functions as F
catalog = "workspace"
transactions = spark.table(f"{catalog}.silver.transactions")
reconciliation = spark.table(f"{catalog}.silver.settlement_reconciliation")
risk = spark.table(f"{catalog}.silver.transaction_risk_indicators")

metrics = (transactions.withColumn("business_date", F.to_date("transaction_ts"))
    .groupBy("business_date", "currency", "channel", "event_type")
    .agg(F.countDistinct("event_id").alias("event_count"),
         F.countDistinct("transaction_id").alias("transaction_count"),
         F.sum("amount").alias("gross_amount")))
metrics.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.gold.daily_transaction_metrics")

recon_metrics = (reconciliation.groupBy("reconciliation_status", "currency")
    .agg(F.count("*").alias("reference_count"),
         F.sum("transaction_amount").alias("transaction_amount"),
         F.sum("settled_amount").alias("settled_amount")))
recon_metrics.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.gold.daily_reconciliation_metrics")

risk.filter("has_risk_indicator = true").write.format("delta").mode("overwrite").saveAsTable(
    f"{catalog}.gold.transaction_risk_review_queue")
display(metrics)
display(recon_metrics)

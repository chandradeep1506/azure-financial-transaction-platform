# Databricks notebook source
# MAGIC %md
# MAGIC # 02 - Silver validation, deduplication, risk indicators and reconciliation

# COMMAND ----------
# Set this to the Workspace folder containing the uploaded financial_platform package.
import sys
sys.path.insert(0, "/Workspace/Users/YOUR_EMAIL/financial-transaction-platform/src")

from pyspark.sql import functions as F
from financial_platform.transformations import validate_and_deduplicate
from financial_platform.risk_rules import add_explainable_risk_indicators
from financial_platform.reconciliation import reconcile_transactions

catalog = "workspace"
raw = spark.table(f"{catalog}.bronze.transactions_raw")
valid, rejected = validate_and_deduplicate(raw)

(valid.withColumn("_processed_at_utc", F.current_timestamp())
 .write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.silver.transactions"))
(rejected.withColumn("_quarantined_at_utc", F.current_timestamp())
 .write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.silver.transactions_quarantine"))

risk = add_explainable_risk_indicators(valid)
risk.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.silver.transaction_risk_indicators")

settlements = spark.table(f"{catalog}.bronze.settlements_raw")
recon = reconcile_transactions(valid, settlements)
recon.write.format("delta").mode("overwrite").saveAsTable(f"{catalog}.silver.settlement_reconciliation")

print("Valid:", valid.count(), "Rejected:", rejected.count())
display(recon.orderBy("reconciliation_status"))

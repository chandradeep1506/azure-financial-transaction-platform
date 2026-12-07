# Databricks notebook source
# MAGIC %md
# MAGIC # Event Hubs Kafka-compatible streaming ingestion pattern
# MAGIC Configure secrets and networking in an Azure Databricks workspace. Do not place credentials in source control.

# COMMAND ----------
from pyspark.sql import functions as F
import json

# Use a Key Vault-backed secret scope or approved secret provider.
bootstrap = dbutils.secrets.get("financial-kv-scope", "event-hubs-kafka-bootstrap")
sasl_jaas = dbutils.secrets.get("financial-kv-scope", "event-hubs-kafka-jaas")
topic = "payment-transactions"
catalog = "workspace"
volume = "/Volumes/workspace/streaming/checkpoints/financial"

raw_stream = (spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", bootstrap)
    .option("subscribe", topic)
    .option("startingOffsets", "latest")
    .option("kafka.security.protocol", "SASL_SSL")
    .option("kafka.sasl.mechanism", "PLAIN")
    .option("kafka.sasl.jaas.config", sasl_jaas)
    .load())

events = (raw_stream.selectExpr("CAST(value AS STRING) AS payload",
                                "timestamp AS _event_hubs_enqueued_at")
    .withColumn("parsed", F.from_json("payload", "event_id STRING, transaction_id STRING, account_id STRING, event_type STRING, transaction_ts TIMESTAMP, amount DECIMAL(18,2), currency STRING, channel STRING"))
    .select("parsed.*", "_event_hubs_enqueued_at")
    .withColumn("_ingested_at_utc", F.current_timestamp()))

query = (events.writeStream.format("delta")
    .option("checkpointLocation", f"{volume}/payment-events")
    .outputMode("append")
    .toTable(f"{catalog}.bronze.payment_events_stream"))

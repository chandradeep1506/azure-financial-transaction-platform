from pyspark.sql import DataFrame, functions as F
from pyspark.sql.window import Window

REQUIRED = ["event_id", "transaction_id", "account_id", "event_type",
            "transaction_ts", "amount", "currency", "status", "settlement_reference"]

def validate_and_deduplicate(source: DataFrame):
    """Return (valid, rejected); duplicate delivery events collapse by event_id."""
    typed = (source
        .withColumn("event_id", F.trim("event_id"))
        .withColumn("transaction_id", F.trim("transaction_id"))
        .withColumn("account_id", F.trim("account_id"))
        .withColumn("event_type", F.upper(F.trim("event_type")))
        .withColumn("currency", F.upper(F.trim("currency")))
        .withColumn("amount", F.col("amount").cast("decimal(18,2)"))
        .withColumn("transaction_ts", F.to_timestamp("transaction_ts")))
    reason = (
        F.when(F.col("event_id").isNull() | (F.col("event_id") == ""), "MISSING_EVENT_ID")
         .when(F.col("transaction_id").isNull() | (F.col("transaction_id") == ""), "MISSING_TRANSACTION_ID")
         .when(F.col("account_id").isNull() | (F.col("account_id") == ""), "MISSING_ACCOUNT_ID")
         .when(F.col("amount").isNull(), "INVALID_AMOUNT_FORMAT")
         .when((F.col("amount") < 0) & (F.col("event_type") != "REFUND"), "NEGATIVE_AMOUNT_NOT_REFUND")
         .when(F.col("amount") == 0, "ZERO_AMOUNT")
         .when(F.col("transaction_ts").isNull(), "INVALID_TRANSACTION_TIMESTAMP")
         .when(~F.col("event_type").isin("AUTHORISATION", "CAPTURE", "REFUND", "REVERSAL"), "INVALID_EVENT_TYPE")
         .when(~F.col("currency").rlike("^[A-Z]{3}$"), "INVALID_CURRENCY")
         .when(~F.col("status").isin("POSTED", "PENDING", "DECLINED"), "INVALID_STATUS")
    )
    checked = typed.withColumn("rejection_reason", reason)
    rejected = checked.filter(F.col("rejection_reason").isNotNull())
    valid = checked.filter(F.col("rejection_reason").isNull())
    # In a production contract, event_id must be globally unique per source.
    w = Window.partitionBy("source_system", "event_id").orderBy(F.col("_ingested_at_utc").desc_nulls_last())
    deduped = (valid.withColumn("_rn", F.row_number().over(w))
        .filter(F.col("_rn") == 1).drop("_rn", "rejection_reason"))
    return deduped, rejected

def daily_transaction_metrics(transactions: DataFrame) -> DataFrame:
    return (transactions
        .withColumn("business_date", F.to_date("transaction_ts"))
        .groupBy("business_date", "currency", "channel", "event_type")
        .agg(F.countDistinct("event_id").alias("event_count"),
             F.countDistinct("transaction_id").alias("transaction_count"),
             F.sum("amount").alias("gross_amount")))


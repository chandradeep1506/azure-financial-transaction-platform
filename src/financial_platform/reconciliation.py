from pyspark.sql import DataFrame, functions as F

def reconcile_transactions(transactions: DataFrame, settlements: DataFrame) -> DataFrame:
    """Match posted captures to settlement by reference and currency."""
    t = (transactions.filter((F.col("status") == "POSTED") & (F.col("event_type") == "CAPTURE"))
         .groupBy("settlement_reference", "currency")
         .agg(F.sum("amount").alias("transaction_amount"),
              F.countDistinct("transaction_id").alias("transaction_count"))
         .alias("t"))
    s = (settlements.groupBy("settlement_reference", "currency")
         .agg(F.sum(F.col("settled_amount").cast("decimal(18,2)")).alias("settled_amount"),
              F.countDistinct("settlement_id").alias("settlement_count"))
         .alias("s"))
    condition = (
        (F.col("t.settlement_reference") == F.col("s.settlement_reference")) &
        (F.col("t.currency") == F.col("s.currency"))
    )
    joined = t.join(s, condition, "full")
    return (joined
        .select(
            F.coalesce(F.col("t.settlement_reference"), F.col("s.settlement_reference")).alias("settlement_reference"),
            F.coalesce(F.col("t.currency"), F.col("s.currency")).alias("currency"),
            F.col("t.transaction_amount"),
            F.col("t.transaction_count"),
            F.col("s.settled_amount"),
            F.col("s.settlement_count"))
        .withColumn(
            "reconciliation_status",
            F.when(F.col("transaction_amount").isNull(), "SETTLEMENT_WITHOUT_TRANSACTION")
             .when(F.col("settled_amount").isNull(), "MISSING_SETTLEMENT")
             .when(F.col("settlement_count") > 1, "DUPLICATE_SETTLEMENT")
             .when(F.col("transaction_amount") != F.col("settled_amount"), "AMOUNT_MISMATCH")
             .otherwise("MATCHED")))

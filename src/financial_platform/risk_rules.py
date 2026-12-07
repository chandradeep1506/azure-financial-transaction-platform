from pyspark.sql import DataFrame, functions as F
from pyspark.sql.window import Window

def add_explainable_risk_indicators(transactions: DataFrame,
                                    high_value_threshold: str = "50000.00",
                                    velocity_window_minutes: int = 10,
                                    velocity_count_threshold: int = 3) -> DataFrame:
    """Add transparent demo flags; these are not fraud decisions."""
    amount_limit = F.lit(high_value_threshold).cast("decimal(18,2)")
    w = (Window.partitionBy("account_id")
         .orderBy(F.col("transaction_ts").cast("long"))
         .rangeBetween(-velocity_window_minutes * 60, 0))
    result = (transactions
        .withColumn("_events_in_velocity_window", F.count("event_id").over(w))
        .withColumn("flag_high_value", F.col("amount") >= amount_limit)
        .withColumn("flag_velocity", F.col("_events_in_velocity_window") >= velocity_count_threshold)
        .withColumn("risk_reasons",
            F.concat_ws("|",
                F.when(F.col("flag_high_value"), F.lit("HIGH_VALUE")),
                F.when(F.col("flag_velocity"), F.lit("HIGH_VELOCITY"))))
        .withColumn("has_risk_indicator",
            F.col("flag_high_value") | F.col("flag_velocity")))
    return result

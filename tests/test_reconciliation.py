from pathlib import Path
import sys
import pytest
pytest.importorskip("pyspark")
from pyspark.sql import SparkSession
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from financial_platform.reconciliation import reconcile_transactions

def test_reconciliation_detects_match_and_amount_mismatch(spark=None):
    # The fixture is created locally to keep this test independently runnable.
    spark = (SparkSession.builder.master("local[1]").appName("recon-test")
             .config("spark.ui.enabled", "false").getOrCreate())
    try:
        tx = spark.createDataFrame([
            ("R1","INR","POSTED","CAPTURE","10.00","T1"),
            ("R2","INR","POSTED","CAPTURE","20.00","T2")],
            "settlement_reference string, currency string, status string, event_type string, amount string, transaction_id string")
        st = spark.createDataFrame([
            ("R1","INR","10.00","S1"),
            ("R2","INR","18.00","S2")],
            "settlement_reference string, currency string, settled_amount string, settlement_id string")
        result = {r.settlement_reference:r.reconciliation_status for r in reconcile_transactions(tx, st).collect()}
        assert result == {"R1":"MATCHED", "R2":"AMOUNT_MISMATCH"}
    finally:
        spark.stop()

from datetime import datetime
import sys
from pathlib import Path
import pytest

pytest.importorskip("pyspark")
from pyspark.sql import SparkSession
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from financial_platform.transformations import validate_and_deduplicate, daily_transaction_metrics

@pytest.fixture(scope="session")
def spark():
    s = (SparkSession.builder.master("local[1]").appName("financial-platform-tests")
         .config("spark.ui.enabled", "false").config("spark.sql.shuffle.partitions", "1").getOrCreate())
    yield s
    s.stop()

def test_invalid_zero_amount_quarantined_and_duplicate_event_collapsed(spark):
    schema = """event_id string, transaction_id string, account_id string, customer_token string,
    event_type string, transaction_ts string, amount string, currency string, merchant_id string,
    channel string, status string, source_system string, settlement_reference string,
    _ingested_at_utc timestamp"""
    rows = [
        ("E1","T1","A1","C1","CAPTURE","2026-01-01T10:00:00Z","100.00","INR","M1","WEB","POSTED","S1","R1",datetime(2026,1,1,10,1)),
        ("E1","T1","A1","C1","CAPTURE","2026-01-01T10:00:00Z","100.00","INR","M1","WEB","POSTED","S1","R1",datetime(2026,1,1,10,2)),
        ("E2","T2","A2","C2","CAPTURE","2026-01-01T10:01:00Z","0","INR","M2","POS","POSTED","S1","R2",datetime(2026,1,1,10,2)),
    ]
    df = spark.createDataFrame(rows, schema)
    valid, rejected = validate_and_deduplicate(df)
    assert valid.count() == 1
    assert rejected.count() == 1
    assert rejected.first().rejection_reason == "ZERO_AMOUNT"

import pytest
import pandas as pd
from sqlalchemy import text
from src.load import get_postgres_engine, load_to_postgres


def test_get_postgres_engine():
    #Test that engine is created.
    engine = get_postgres_engine()
    assert engine is not None

def test_database_connection():
    #Test database connection.
    engine = get_postgres_engine()
    with engine.connect() as connection:
        assert connection is not None

def test_load_to_postgres():
    #Test load with small DataFrame.
    df = pd.DataFrame({
        "Invoice": ["TEST001"],
        "StockCode": ["12345"],
        "Description": ["TEST ITEM"],
        "Quantity": [1],
        "InvoiceDate": pd.to_datetime(["2024-01-01"]),
        "Price": [9.99],
        "Customer ID": pd.array([12345], dtype="Int64"),
        "Country": ["United Kingdom"]
    })

    #Load to test table
    load_to_postgres(df, "test_online_retail")

    #Verify data was loaded
    engine = get_postgres_engine()
    result = pd.read_sql("SELECT COUNT(*) as cnt FROM test_online_retail", engine)
    assert result["cnt"].iloc[0] == 1

    #Cleanup test table
    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS test_online_retail"))
        conn.commit()
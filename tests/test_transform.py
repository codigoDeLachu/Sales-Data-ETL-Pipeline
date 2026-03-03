import pytest
import pandas as pd
from src.transform import transform_extract_online_retail_ii


@pytest.fixture
def sample_raw_df():
    #Create sample test data.
    return pd.DataFrame({
        "Invoice": ["489434", "489434", "489434", "C489435", "489436", "489436"],
        "StockCode": ["85048", "POST", "79321", "85048", "85048", "22197"],
        "Description": ["LAMP", "POSTAGE", "GLASS", "LAMP", None, "POPCORN"],
        "Quantity": [6, 1, 6, -6, 5, -3],
        "InvoiceDate": pd.to_datetime(["2009-12-01"] * 6),
        "Price": [3.39, 5.0, 2.1, 3.39, 3.39, 0.0],
        "Customer ID": [17850.0, 17850.0, 17850.0, 17850.0, None, None],
        "Country": ["United Kingdom"] * 6
    })

def test_transform_returns_df(sample_raw_df):
    #Test that function returns DataFrame.
    result = transform_extract_online_retail_ii(sample_raw_df)
    assert isinstance(result, pd.DataFrame)

def test_transform_removes_duplicates():
    #Test that duplicates are removed.
    df = pd.DataFrame({
        "Invoice": ["489434", "489434"],
        "StockCode": ["85048", "85048"],
        "Description": ["LAMP", "LAMP"],
        "Quantity": [6, 6],
        "InvoiceDate": pd.to_datetime(["2009-12-01", "2009-12-01"]),
        "Price": [3.39, 3.39],
        "Customer ID": [17850.0, 17850.0],
        "Country": ["United Kingdom", "United Kingdom"]
    })
    result = transform_extract_online_retail_ii(df)
    assert len(result) == 1

def test_transform_invoice_is_string(sample_raw_df):
    #Test that Invoice is converted to string.
    result = transform_extract_online_retail_ii(sample_raw_df)
    assert result["Invoice"].dtype == "object"

def test_transform_removes_null_descriptions(sample_raw_df):
    #Test that null Descriptions are removed.
    result = transform_extract_online_retail_ii(sample_raw_df)
    assert result["Description"].isna().sum() == 0

def test_transform_removes_special_stockcodes(sample_raw_df):
    #Test that special StockCodes are removed.
    result = transform_extract_online_retail_ii(sample_raw_df)
    assert "POST" not in result["StockCode"].values

def test_transform_removes_stock_adjustments(sample_raw_df):
    #Test that stock adjustments are removed (negative qty without C prefix).
    result = transform_extract_online_retail_ii(sample_raw_df)
    non_cancel_negatives = result[
        (result["Quantity"] < 0) & (~result["Invoice"].str.startswith("C"))
    ]
    assert len(non_cancel_negatives) == 0

def test_transform_customer_id_is_int64(sample_raw_df):
    #Test that Customer ID is Int64.
    result = transform_extract_online_retail_ii(sample_raw_df)
    assert result["Customer ID"].dtype == "Int64"

def test_transform_index_is_reset(sample_raw_df):
    #Test that index is reset.
    result = transform_extract_online_retail_ii(sample_raw_df)
    assert list(result.index) == list(range(len(result)))
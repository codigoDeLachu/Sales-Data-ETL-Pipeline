import pytest
import pandas as pd
from pathlib import Path

#Importing function
from src.extract import extract_online_retail_ii_excel

#Test that function returns DataFrame
def test_extract_returns_df():
    result = extract_online_retail_ii_excel()
    assert isinstance(result, pd.DataFrame)

#Test that returned form function DataFrame has data
def test_extract_is_empty():
    result = extract_online_retail_ii_excel()
    assert len(result) > 0

#Test that returned from function DataFrame has expected columns
def test_extract_has_expected_columns():
    result = extract_online_retail_ii_excel()
    expected_columns = ["Invoice", "StockCode", "Description", "Quantity", "InvoiceDate", "Price", "Customer ID", "Country"]
    assert list(result.columns) == expected_columns

#Test that index is reset 
def test_extract_index_is_reset():
    result = extract_online_retail_ii_excel()
    expected_index = list(range(len(result)))
    assert list(result.index) == expected_index
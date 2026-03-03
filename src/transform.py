import pandas as pd

def transform_extract_online_retail_ii(df: pd.DataFrame) -> pd.DataFrame:
    #Copy to avoid SettingWithCopyWarning
    df = df.copy()

    #Remove duplicates
    df = df.drop_duplicates()

    #Convert Invoice to string
    df["Invoice"] = df["Invoice"].astype(str)

    #Drop rows with null Description
    df = df.dropna(subset=["Description"])

    #Remove special StockCodes which are non-product entries
    df = df[~df["StockCode"].astype(str).str.match(r'^[A-Za-z]+$')]

    #Remove stock adjustments (negative quantity without "C" invoice prefix)
    df = df[~((df["Quantity"] < 0) & (~df["Invoice"].str.startswith("C")))]

    #Handle Customer ID nulls
    #Remove rows where Customer ID is null AND Quantity < 0
    df = df[~((df["Customer ID"].isna()) & (df["Quantity"] < 0))]
    #Remove rows where Customer ID is null AND Price <= 0
    df = df[~((df["Customer ID"].isna()) & (df["Price"] <= 0))]
    # Convert Customer ID to Int64 (nullable integer)
    df["Customer ID"] = df["Customer ID"].astype("Int64")

    #Reset index
    df = df.reset_index(drop=True)

    return df
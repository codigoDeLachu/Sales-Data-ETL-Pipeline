from src.extract import extract_online_retail_ii_excel
from src.transform import transform_extract_online_retail_ii
from src.load import load_to_postgres

df = extract_online_retail_ii_excel()
print(f"Extracted {len(df)} rows")

df = transform_extract_online_retail_ii(df)
print(f"Transformed to {df} rows")

load_to_postgres(df, "online_retail")
print("ETL complete")
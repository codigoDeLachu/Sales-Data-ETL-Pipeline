import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
import pandas as pd

load_dotenv()

def get_postgres_engine():
    #Create and return a PostgreSQL engine.
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT")
    db_name = os.getenv("DB_NAME")
    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")

    if db_password:
        connection_string = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    else:
        connection_string = f"postgresql://{db_user}@{db_host}:{db_port}/{db_name}"
    
    return create_engine(connection_string)

def load_to_postgres(df: pd.DataFrame, table_name: str) -> None:
    #Lodad DataFrame to PostgreSQL table.
    engine = get_postgres_engine()

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print (f"Loaded {len(df)} rows to '{table_name}' table")
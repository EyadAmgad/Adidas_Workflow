from preprocessing import process_date
import pandas as pd
from sqlalchemy import create_engine
import os 

from dotenv import load_dotenv

load_dotenv()


def get_engine():
    username = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST")
    port = os.getenv("POSTGRES_PORT")
    database = os.getenv("POSTGRES_DB")

    engine = create_engine(
        f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
    )
    return engine
def load_dataframe_to_postgres(df: pd.DataFrame, table_name: str):
    engine = get_engine()

    df.to_sql(
        table_name,
        engine,
        if_exists="append",   # or "replace"
        index=False
    )

    print(f"DataFrame successfully loaded into table '{table_name}'.")

data = process_date()
print(data.info())
load_dataframe_to_postgres(data, "adidas_sales")

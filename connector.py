from preprocessing import process_date
import pandas as pd
from sqlalchemy import create_engine
import os 

from dotenv import load_dotenv

load_dotenv()


def get_engine():
    username = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = 'localhost' #os.getenv("POSTGRES_HOST")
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

def extract_from_postgres(table_name: str, output_file: str = None):
    """Extract data from PostgreSQL table to a DataFrame or CSV file."""
    engine = get_engine()
    
    query = f"SELECT * FROM {table_name}"
    df = pd.read_sql(query, engine)
    
    if output_file:
        df.to_csv(output_file, index=False)
        print(f"Data exported to '{output_file}'")
    
    return df

# Example usage:
# Load data to Postgres
# data = process_date()
# print(data.info())
# load_dataframe_to_postgres(data, "adidas_sales")

# Extract data from Postgres
extracted_df = extract_from_postgres("adidas_sales", "data/extracted_adidas_sales.csv")
print(extracted_df.head())

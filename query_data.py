import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

def get_engine():
    username = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = 'localhost'
    port = os.getenv("POSTGRES_PORT")
    database = os.getenv("POSTGRES_DB")

    engine = create_engine(
        f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
    )
    return engine

def query_postgres(query: str):
    """Run a SQL query and return results as DataFrame."""
    engine = get_engine()
    df = pd.read_sql(query, engine)
    return df

# Get all data from warehouse.fact_sales table
df = query_postgres("SELECT * FROM warehouse.fact_sales")

# Save to CSV
df.to_csv("output/fact_sales.csv", index=False)
print("Data saved to 'output/fact_sales.csv'")

print(df.head(10))
print(f"\nTotal rows: {len(df)}")
print(f"\nColumns: {df.columns.tolist()}")

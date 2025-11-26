import pandas as pd
# Load the dataset
def process_date():
    df = pd.read_csv('data/Adidas Sales.csv')

    #Cleaning Monetary Columns
    df['Price per Unit'] = df['Price per Unit'].replace('[\$,]', '', regex=True)
    df['Total Sales'] = df['Total Sales'].replace('[\$,]', '', regex=True)
    df['Units Sold'] = df['Units Sold'].replace(',', '', regex=True)
    df['Operating Profit'] = df['Operating Profit'].replace('[\$,]', '', regex=True)

    # Casting Columns to appropriate data types
    df['Retailer'] = df['Retailer'].astype('category')
    df['Invoice Date'] = pd.to_datetime(df['Invoice Date'])
    df['Region'] = df['Region'].astype('category')
    df['State'] = df['State'].astype('category')
    df['City'] = df['City'].astype('category')
    df['Product'] = df['Product'].astype('category')
    df['Total Sales'] = pd.to_numeric(df['Total Sales'], errors='coerce')
    df['Sales Method'] = df['Sales Method'].astype('category')
    df['Price per Unit'] = pd.to_numeric(df['Price per Unit'], errors='coerce')
    df['Operating Profit'] = pd.to_numeric(df['Operating Profit'], errors='coerce')
    df['Units Sold'] = pd.to_numeric(df['Units Sold'], errors='coerce')

    # Fixing the null values
    df.loc[df['Price per Unit'].isna(), 'Price per Unit'] = (
        df['Total Sales'] / df['Units Sold']
    )
    # Extract Date Features 
    df['Invoice Date Year'] = df['Invoice Date'].dt.year
    df['Invoice Date Month'] = df['Invoice Date'].dt.month_name()
    df['Invoice Date Day'] = df['Invoice Date'].dt.day
    df['Invoice Date Month'] = df['Invoice Date Month'].astype('category')

    print(df.columns)
    return df

process_date()
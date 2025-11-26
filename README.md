# Adidas Sales Data Pipeline

A data engineering workflow for processing and storing Adidas sales data using Python, PostgreSQL, and Docker.

## 📁 Project Structure

```
Adidas_Workflow/
├── data/
│   └── Adidas Sales.csv          # Raw sales data
├── output/
│   └── fact_sales.csv            # Extracted data from PostgreSQL
├── preprocessing.py              # Data cleaning and transformation
├── connector.py                  # PostgreSQL connection and data loading
├── query_data.py                 # Extract data from PostgreSQL
├── docker-compose.yaml           # Docker services configuration
├── Dockerfile                    # ETL container configuration
├── requirements.txt              # Python dependencies
├── .env                          # Environment variables
└── README.md
```

## 🚀 Features

- **Data Preprocessing**: Cleans monetary columns, handles null values, extracts date features
- **PostgreSQL Integration**: Loads processed data into PostgreSQL database
- **Docker Support**: Containerized PostgreSQL, pgAdmin, and ETL services
- **Data Extraction**: Query and export data from PostgreSQL to CSV

## 🛠️ Setup

### Prerequisites

- Python 3.10+
- Docker & Docker Compose
- Conda (optional, for virtual environment)

### 1. Clone the repository

```bash
git clone <repository-url>
cd Adidas_Workflow
```

### 2. Create and configure `.env` file

```env
# PostgreSQL Configuration
POSTGRES_USER=adidas
POSTGRES_PASSWORD=adidas123
POSTGRES_DB=adidas_db
POSTGRES_PORT=5432
POSTGRES_HOST=postgres

# pgAdmin Configuration
PGADMIN_DEFAULT_EMAIL=admin@admin.com
PGADMIN_DEFAULT_PASSWORD=admin
PGADMIN_PORT=8080
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Start Docker services

```bash
docker-compose up -d
```

## 📊 Usage

### Run the ETL Pipeline

**Option 1: Run locally**
```bash
python connector.py
```

**Option 2: Run via Docker**
```bash
docker-compose up etl
```

### Extract Data from PostgreSQL

```bash
python query_data.py
```

This will query `warehouse.fact_sales` and save the data to `output/fact_sales.csv`.

### Access pgAdmin

1. Open browser: `http://localhost:8080`
2. Login with:
   - Email: `admin@admin.com`
   - Password: `admin`
3. Add server connection:
   - Host: `postgres`
   - Port: `5432`
   - Database: `adidas_db`
   - Username: `adidas`
   - Password: `adidas123`

## 📦 Data Pipeline Steps

### 1. Preprocessing (`preprocessing.py`)

- Removes `$` and `,` from monetary columns
- Converts columns to appropriate data types (category, datetime, numeric)
- Handles null values in `Price per Unit`
- Extracts date features: Year, Month, Day

### 2. Loading (`connector.py`)

- Connects to PostgreSQL using SQLAlchemy
- Loads processed DataFrame to `adidas_sales` table

### 3. Extraction (`query_data.py`)

- Queries data from `warehouse.fact_sales`
- Exports results to CSV in `output/` directory

## 🗄️ Database Schema

### Table: `warehouse.fact_sales`

| Column           | Type    | Description              |
|------------------|---------|--------------------------|
| sales_id         | INT     | Primary key              |
| retailer_key     | INT     | Foreign key to retailer  |
| product_key      | INT     | Foreign key to product   |
| date_key         | INT     | Foreign key to date      |
| store_key        | INT     | Foreign key to store     |
| units_sold       | INT     | Number of units sold     |
| price_per_unit   | FLOAT   | Price per unit           |
| total_sales      | FLOAT   | Total sales amount       |
| operating_profit | FLOAT   | Operating profit         |

## 🐳 Docker Services

| Service   | Port | Description                    |
|-----------|------|--------------------------------|
| postgres  | 5432 | PostgreSQL database            |
| pgadmin   | 8080 | pgAdmin web interface          |
| etl       | -    | ETL pipeline container         |

## 📝 Requirements

```
pandas
sqlalchemy
psycopg2-binary
python-dotenv
```

## 📄 License

This project is for educational and demonstration purposes.

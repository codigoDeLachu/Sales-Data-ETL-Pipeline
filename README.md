# E-commerce ETL Pipeline

ETL pipeline for analyzing online retail transaction data using Python and PostgreSQL.

## Project Overview

This project extracts transaction data from Excel files, transforms it for analysis, and loads it into a PostgreSQL database. Includes SQL queries for business intelligence analysis.

## Tech Stack

- **Python 3.11**
- **pandas** - Data manipulation
- **SQLAlchemy** - Database ORM
- **PostgreSQL** - Data warehouse
- **pytest** - Testing

## Data Source

Download the dataset from [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
and place it in `data/raw/online_retail_II.xlsx`. Excel file is too big for GitHub.

## Project Structure
```
EcommercePython/
├── data/
│   ├── raw/              # Source Excel files
├── notebooks/            # Jupyter notebooks for exploration
├── output/               # SQL query results
├── sql/                  # Analysis queries
├── src/
│   ├── extract.py        # Data extraction
│   ├── transform.py      # Data transformation
│   └── load.py           # Database loading
├── tests/                # Unit tests
├── run_etl.py            # Main ETL script
└── requirements.txt
```
## Data Pipeline

1. **Extract** - Load data from Excel (2 sheets, ~1M rows)
2. **Transform** - Clean data:
    - Remove duplicates
    - Handle null values
    - Filter non-product entries
    - Remove stock adjustments
3. **Load** - Insert into PostgreSQL (~1,021,351 rows)

## SQL Analysis

| Query | Description |
|-------|-------------|
| Total Sales by Country | Revenue breakdown by region |
| Top Selling Products | Best performers by quantity/revenue |
| Monthly Revenue Trends | Sales patterns over time |
| Customer RFM Analysis | Customer segmentation |
| Cancellation Rate | Order cancellation metrics |
| Average Order Value | Transaction value analysis |

## Setup

1. Clone the repository
2. Create virtual environment:
    ```bash
    python -m venv venv
    #macOS/Linux
    source venv/bin/activate
    #Windows
    venv\Scripts\activate
3. Install dependencies:
pip install -r requirements.txt
4. Create .env file (see .env.example)
5. Create PostgreSQL database:
psql -U your_user -d postgres -c "CREATE DATABASE your_db_name;"
6. Run ETL:
python run_etl.py

## Testing
pytest tests/ -v

## Key Findings

- Total Revenue: £19.6M across 39,574 orders
- Top Market: United Kingdom (85% of revenue)
- Cancellation Rate: 15.57%
- Average Order Value: £496.79
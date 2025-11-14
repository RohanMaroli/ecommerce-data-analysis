# E-Commerce Data Analysis Project

This project demonstrates:
1. Generation of synthetic e-commerce data
2. Data ingestion into SQLite database
3. SQL queries with table joins for analysis

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Generate synthetic data:
```bash
python generate_data.py
```

3. Ingest data into SQLite:
```bash
python ingest_data.py
```

4. Run SQL queries:
```bash
python run_queries.py
```

## Project Structure

- `generate_data.py` - Generates synthetic e-commerce data
- `ingest_data.py` - Ingests data into SQLite database
- `run_queries.py` - Executes SQL queries with joins
- `data/` - Directory containing generated data files
- `ecommerce.db` - SQLite database file


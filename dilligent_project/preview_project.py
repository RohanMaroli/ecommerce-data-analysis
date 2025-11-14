"""
Project Preview - Shows overview of the e-commerce data analysis project
"""

import os
import sqlite3
import pandas as pd

def print_section(title):
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)

def main():
    print("\n" + "="*80)
    print("  E-COMMERCE DATA ANALYSIS PROJECT - PREVIEW")
    print("="*80)
    
    # Project Structure
    print_section("PROJECT STRUCTURE")
    files = [
        ("generate_data.py", "Generates 5 CSV files with synthetic e-commerce data"),
        ("ingest_data.py", "Ingests CSV data into SQLite database"),
        ("run_queries.py", "Executes SQL queries with table joins"),
        ("requirements.txt", "Python dependencies"),
        ("README.md", "Project documentation"),
        ("ecommerce.db", "SQLite database (generated)"),
    ]
    
    for file, desc in files:
        exists = "✓" if os.path.exists(file) else "✗"
        print(f"  {exists} {file:25} - {desc}")
    
    # Data Files
    print_section("GENERATED DATA FILES")
    data_dir = "data"
    if os.path.exists(data_dir):
        csv_files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
        for csv_file in sorted(csv_files):
            filepath = os.path.join(data_dir, csv_file)
            df = pd.read_csv(filepath)
            print(f"  ✓ {csv_file:25} - {len(df):4} records")
    
    # Database Schema
    print_section("DATABASE SCHEMA")
    if os.path.exists('ecommerce.db'):
        conn = sqlite3.connect('ecommerce.db')
        cursor = conn.cursor()
        
        # Get all tables
        tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        
        for table in tables:
            table_name = table[0]
            # Get row count
            count = cursor.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
            # Get columns
            columns = cursor.execute(f"PRAGMA table_info({table_name})").fetchall()
            col_names = [col[1] for col in columns]
            print(f"\n  Table: {table_name} ({count} records)")
            print(f"    Columns: {', '.join(col_names)}")
        
        conn.close()
    else:
        print("  Database not found. Run ingest_data.py first.")
    
    # Sample Queries Preview
    print_section("SQL QUERIES AVAILABLE")
    queries = [
        "Top 10 Customers by Total Spending",
        "Top 10 Products by Revenue",
        "Recent Delivered Orders with Payment Details",
        "Category Performance Analysis",
        "Customer Order History with Item Details",
        "Monthly Sales Summary",
        "Payment Method Analysis"
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"  {i}. {query}")
    
    # Quick Stats
    print_section("QUICK STATISTICS")
    if os.path.exists('ecommerce.db'):
        conn = sqlite3.connect('ecommerce.db')
        
        stats = [
            ("Total Customers", "SELECT COUNT(*) FROM customers"),
            ("Total Products", "SELECT COUNT(*) FROM products"),
            ("Total Orders", "SELECT COUNT(*) FROM orders"),
            ("Total Revenue", "SELECT SUM(total_amount) FROM orders"),
            ("Product Categories", "SELECT COUNT(DISTINCT category) FROM products"),
        ]
        
        for label, query in stats:
            try:
                result = conn.execute(query).fetchone()[0]
                if label == "Total Revenue":
                    print(f"  {label:25} ${result:,.2f}")
                else:
                    print(f"  {label:25} {result:,}")
            except:
                print(f"  {label:25} N/A")
        
        conn.close()
    
    print("\n" + "="*80)
    print("  To run the project:")
    print("    1. python generate_data.py  - Generate data")
    print("    2. python ingest_data.py    - Ingest to database")
    print("    3. python run_queries.py    - Run SQL queries")
    print("="*80 + "\n")

if __name__ == '__main__':
    main()


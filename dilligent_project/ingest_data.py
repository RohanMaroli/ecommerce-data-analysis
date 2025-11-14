"""
Ingest e-commerce data from CSV files into SQLite database.
This script reads the generated CSV files and creates a normalized database schema.
"""

import sqlite3
import csv
import os

def create_database_schema(conn):
    """Create the database schema with all tables."""
    cursor = conn.cursor()
    
    # Create customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            address TEXT,
            city TEXT,
            state TEXT,
            zip_code TEXT,
            registration_date DATE
        )
    ''')
    
    # Create products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT,
            price REAL NOT NULL,
            stock_quantity INTEGER,
            supplier TEXT,
            description TEXT
        )
    ''')
    
    # Create orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date DATE NOT NULL,
            total_amount REAL NOT NULL,
            status TEXT,
            shipping_address TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    ''')
    
    # Create order_items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')
    
    # Create payments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_method TEXT NOT NULL,
            amount REAL NOT NULL,
            payment_date DATE NOT NULL,
            status TEXT,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    ''')
    
    conn.commit()
    print("Database schema created successfully!")

def ingest_csv_to_table(conn, csv_file, table_name):
    """Ingest data from a CSV file into a database table."""
    if not os.path.exists(csv_file):
        print(f"Warning: {csv_file} not found. Skipping...")
        return
    
    cursor = conn.cursor()
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        
        if not rows:
            print(f"Warning: {csv_file} is empty. Skipping...")
            return
        
        # Get column names from CSV
        columns = list(rows[0].keys())
        placeholders = ','.join(['?' for _ in columns])
        columns_str = ','.join(columns)
        
        # Clear existing data (optional - remove if you want to append)
        cursor.execute(f'DELETE FROM {table_name}')
        
        # Insert data
        for row in rows:
            values = [row[col] for col in columns]
            cursor.execute(
                f'INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})',
                values
            )
    
    conn.commit()
    count = cursor.execute(f'SELECT COUNT(*) FROM {table_name}').fetchone()[0]
    print(f"Ingested {count} records into {table_name} from {csv_file}")

def main():
    """Main function to ingest all data files."""
    db_name = 'ecommerce.db'
    
    # Remove existing database if it exists
    if os.path.exists(db_name):
        os.remove(db_name)
        print(f"Removed existing {db_name}")
    
    # Connect to database
    conn = sqlite3.connect(db_name)
    print(f"Connected to {db_name}")
    
    try:
        # Create schema
        create_database_schema(conn)
        
        # Ingest data files
        data_files = {
            'data/customers.csv': 'customers',
            'data/products.csv': 'products',
            'data/orders.csv': 'orders',
            'data/order_items.csv': 'order_items',
            'data/payments.csv': 'payments'
        }
        
        print("\nIngesting data files...")
        for csv_file, table_name in data_files.items():
            ingest_csv_to_table(conn, csv_file, table_name)
        
        # Verify data
        print("\n=== Data Verification ===")
        cursor = conn.cursor()
        tables = ['customers', 'products', 'orders', 'order_items', 'payments']
        for table in tables:
            count = cursor.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
            print(f"{table}: {count} records")
        
        print(f"\n✅ Data ingestion complete! Database saved as {db_name}")
        
    except Exception as e:
        print(f"Error during ingestion: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == '__main__':
    main()


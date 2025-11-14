"""
Execute SQL queries with table joins for e-commerce data analysis.
This script demonstrates various SQL queries joining multiple tables.
"""

import sqlite3
import os
import pandas as pd
from tabulate import tabulate

def execute_query(conn, query, description):
    """Execute a SQL query and display results."""
    print(f"\n{'='*80}")
    print(f"Query: {description}")
    print(f"{'='*80}")
    
    try:
        df = pd.read_sql_query(query, conn)
        
        if df.empty:
            print("No results found.")
        else:
            print(f"\nResults ({len(df)} rows):")
            print(tabulate(df, headers='keys', tablefmt='grid', showindex=False))
        
        return df
    except Exception as e:
        print(f"Error executing query: {e}")
        return None

def main():
    """Main function to run all SQL queries."""
    db_name = 'ecommerce.db'
    
    if not os.path.exists(db_name):
        print(f"Error: {db_name} not found. Please run ingest_data.py first.")
        return
    
    conn = sqlite3.connect(db_name)
    
    try:
        print("="*80)
        print("E-COMMERCE DATA ANALYSIS - SQL QUERIES WITH JOINS")
        print("="*80)
        
        # Query 1: Customer order summary with total spending
        query1 = '''
            SELECT 
                c.customer_id,
                c.first_name || ' ' || c.last_name AS customer_name,
                c.email,
                COUNT(o.order_id) AS total_orders,
                SUM(o.total_amount) AS total_spent,
                AVG(o.total_amount) AS avg_order_value
            FROM customers c
            LEFT JOIN orders o ON c.customer_id = o.customer_id
            GROUP BY c.customer_id, c.first_name, c.last_name, c.email
            ORDER BY total_spent DESC
            LIMIT 10
        '''
        execute_query(conn, query1, "Top 10 Customers by Total Spending")
        
        # Query 2: Product sales analysis with order details
        query2 = '''
            SELECT 
                p.product_id,
                p.product_name,
                p.category,
                p.price,
                SUM(oi.quantity) AS total_quantity_sold,
                SUM(oi.subtotal) AS total_revenue,
                COUNT(DISTINCT oi.order_id) AS number_of_orders
            FROM products p
            INNER JOIN order_items oi ON p.product_id = oi.product_id
            GROUP BY p.product_id, p.product_name, p.category, p.price
            ORDER BY total_revenue DESC
            LIMIT 10
        '''
        execute_query(conn, query2, "Top 10 Products by Revenue")
        
        # Query 3: Order details with customer and payment information
        query3 = '''
            SELECT 
                o.order_id,
                c.first_name || ' ' || c.last_name AS customer_name,
                o.order_date,
                o.total_amount AS order_total,
                o.status AS order_status,
                p.payment_method,
                p.amount AS payment_amount,
                p.status AS payment_status
            FROM orders o
            INNER JOIN customers c ON o.customer_id = c.customer_id
            LEFT JOIN payments p ON o.order_id = p.order_id
            WHERE o.status = 'Delivered'
            ORDER BY o.order_date DESC
            LIMIT 15
        '''
        execute_query(conn, query3, "Recent Delivered Orders with Payment Details")
        
        # Query 4: Category performance analysis
        query4 = '''
            SELECT 
                p.category,
                COUNT(DISTINCT p.product_id) AS product_count,
                COUNT(oi.item_id) AS items_sold,
                SUM(oi.subtotal) AS category_revenue,
                AVG(oi.unit_price) AS avg_item_price
            FROM products p
            LEFT JOIN order_items oi ON p.product_id = oi.product_id
            GROUP BY p.category
            ORDER BY category_revenue DESC
        '''
        execute_query(conn, query4, "Category Performance Analysis")
        
        # Query 5: Customer order history with item details
        query5 = '''
            SELECT 
                c.customer_id,
                c.first_name || ' ' || c.last_name AS customer_name,
                o.order_id,
                o.order_date,
                p.product_name,
                oi.quantity,
                oi.unit_price,
                oi.subtotal,
                o.total_amount AS order_total
            FROM customers c
            INNER JOIN orders o ON c.customer_id = o.customer_id
            INNER JOIN order_items oi ON o.order_id = oi.order_id
            INNER JOIN products p ON oi.product_id = p.product_id
            WHERE c.customer_id IN (
                SELECT customer_id 
                FROM orders 
                GROUP BY customer_id 
                HAVING COUNT(*) >= 3
            )
            ORDER BY c.customer_id, o.order_date DESC
            LIMIT 20
        '''
        execute_query(conn, query5, "Customer Order History with Item Details (Customers with 3+ orders)")
        
        # Query 6: Monthly sales summary
        query6 = '''
            SELECT 
                strftime('%Y-%m', o.order_date) AS month,
                COUNT(DISTINCT o.order_id) AS total_orders,
                COUNT(DISTINCT o.customer_id) AS unique_customers,
                SUM(o.total_amount) AS monthly_revenue,
                AVG(o.total_amount) AS avg_order_value
            FROM orders o
            GROUP BY strftime('%Y-%m', o.order_date)
            ORDER BY month DESC
        '''
        execute_query(conn, query6, "Monthly Sales Summary")
        
        # Query 7: Payment method analysis
        query7 = '''
            SELECT 
                p.payment_method,
                COUNT(*) AS transaction_count,
                SUM(p.amount) AS total_amount,
                AVG(p.amount) AS avg_amount,
                SUM(CASE WHEN p.status = 'Completed' THEN 1 ELSE 0 END) AS completed_count,
                SUM(CASE WHEN p.status = 'Failed' THEN 1 ELSE 0 END) AS failed_count
            FROM payments p
            GROUP BY p.payment_method
            ORDER BY total_amount DESC
        '''
        execute_query(conn, query7, "Payment Method Analysis")
        
        print("\n" + "="*80)
        print("✅ All queries executed successfully!")
        print("="*80)
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    main()


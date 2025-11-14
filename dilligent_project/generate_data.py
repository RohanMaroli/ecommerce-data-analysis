"""
Generate synthetic e-commerce data files.
This script creates 5 CSV files with realistic e-commerce data.
"""

import csv
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)
Faker.seed(42)

# Generate customers data
def generate_customers(num=100):
    customers = []
    for i in range(1, num + 1):
        customers.append({
            'customer_id': i,
            'first_name': fake.first_name(),
            'last_name': fake.last_name(),
            'email': fake.email(),
            'phone': fake.phone_number(),
            'address': fake.address().replace('\n', ', '),
            'city': fake.city(),
            'state': fake.state_abbr(),
            'zip_code': fake.zipcode(),
            'registration_date': fake.date_between(start_date='-2y', end_date='today').isoformat()
        })
    return customers

# Generate products data
def generate_products(num=50):
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports', 'Toys', 'Beauty', 'Food']
    products = []
    for i in range(1, num + 1):
        category = random.choice(categories)
        products.append({
            'product_id': i,
            'product_name': fake.catch_phrase(),
            'category': category,
            'price': round(random.uniform(10.00, 500.00), 2),
            'stock_quantity': random.randint(0, 1000),
            'supplier': fake.company(),
            'description': fake.text(max_nb_chars=200)
        })
    return products

# Generate orders data
def generate_orders(num=200, customer_ids=None, product_ids=None):
    orders = []
    for i in range(1, num + 1):
        orders.append({
            'order_id': i,
            'customer_id': random.choice(customer_ids),
            'order_date': fake.date_between(start_date='-1y', end_date='today').isoformat(),
            'total_amount': round(random.uniform(20.00, 1000.00), 2),
            'status': random.choice(['Pending', 'Processing', 'Shipped', 'Delivered', 'Cancelled']),
            'shipping_address': fake.address().replace('\n', ', ')
        })
    return orders

# Generate order_items data
def generate_order_items(num=500, order_ids=None, product_ids=None):
    order_items = []
    item_id = 1
    for order_id in order_ids:
        num_items = random.randint(1, 5)
        for _ in range(num_items):
            product_id = random.choice(product_ids)
            quantity = random.randint(1, 5)
            price = round(random.uniform(10.00, 200.00), 2)
            order_items.append({
                'item_id': item_id,
                'order_id': order_id,
                'product_id': product_id,
                'quantity': quantity,
                'unit_price': price,
                'subtotal': round(quantity * price, 2)
            })
            item_id += 1
    return order_items

# Generate payments data
def generate_payments(num=200, order_ids=None):
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer', 'Cash on Delivery']
    payments = []
    for i in range(1, num + 1):
        payments.append({
            'payment_id': i,
            'order_id': random.choice(order_ids),
            'payment_method': random.choice(payment_methods),
            'amount': round(random.uniform(20.00, 1000.00), 2),
            'payment_date': fake.date_between(start_date='-1y', end_date='today').isoformat(),
            'status': random.choice(['Completed', 'Pending', 'Failed', 'Refunded'])
        })
    return payments

# Main execution
if __name__ == '__main__':
    print("Generating synthetic e-commerce data...")
    
    # Generate data
    customers = generate_customers(100)
    products = generate_products(50)
    customer_ids = [c['customer_id'] for c in customers]
    product_ids = [p['product_id'] for p in products]
    
    orders = generate_orders(200, customer_ids, product_ids)
    order_ids = [o['order_id'] for o in orders]
    
    order_items = generate_order_items(500, order_ids, product_ids)
    payments = generate_payments(200, order_ids)
    
    # Write to CSV files
    files_data = {
        'data/customers.csv': customers,
        'data/products.csv': products,
        'data/orders.csv': orders,
        'data/order_items.csv': order_items,
        'data/payments.csv': payments
    }
    
    for filename, data in files_data.items():
        if data:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)
            print(f"Generated {filename} with {len(data)} records")
    
    print("\nData generation complete! Generated 5 files:")
    print("1. customers.csv")
    print("2. products.csv")
    print("3. orders.csv")
    print("4. order_items.csv")
    print("5. payments.csv")


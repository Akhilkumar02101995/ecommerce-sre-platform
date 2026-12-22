
import os
import psycopg
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read PostgreSQL connection string
DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is not configured")

    return psycopg.connect(DATABASE_URL)


# Create products table
def create_products_table():
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    price NUMERIC(10, 2) NOT NULL,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

        connection.commit()
        print("Products table created successfully!")

    finally:
        connection.close()


# Insert sample products
def insert_sample_products():
    connection = get_connection()

    products = [
        ("Laptop", 55000, "High performance laptop"),
        ("Mobile", 25000, "Android smartphone"),
        ("Headphones", 2000, "Wireless headphones")
    ]

    try:
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO products (name, price, description)
                VALUES (%s, %s, %s)
                """,
                products
            )

        connection.commit()
        print("Sample products inserted successfully!")

    finally:
        connection.close()

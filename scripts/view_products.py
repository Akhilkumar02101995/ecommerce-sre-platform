
import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.db import get_connection

try:
    connection = get_connection()

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, name, price, description
            FROM products
            ORDER BY id;
        """)

        products = cursor.fetchall()

        print("Products stored in PostgreSQL:")

        for product in products:
            print(product)

    connection.close()

except Exception as error:
    print("Failed to retrieve products.")
    print(error)

import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.db import get_connection

try:
    connection = get_connection()

    print("Successfully connected to PostgreSQL!")

    connection.close()

    print("Database connection closed.")

except Exception as error:
    print("Database connection failed.")
    print(error)
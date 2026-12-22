
import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.db import create_products_table

try:
    create_products_table()

except Exception as error:
    print("Table creation failed.")
    print(error)

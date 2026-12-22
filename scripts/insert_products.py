
import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.db import insert_sample_products

try:
    insert_sample_products()

except Exception as error:
    print("Product insertion failed.")
    print(error)

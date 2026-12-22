
import os
import json
import redis
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read Redis connection URL
REDIS_URL = os.getenv("REDIS_URL")

# Create Redis client
redis_client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=True
) if REDIS_URL else None


# Get product from Redis cache
def get_cached_product(product_id: int):
    if redis_client is None:
        return None

    cached_product = redis_client.get(f"product:{product_id}")

    if cached_product:
        return json.loads(cached_product)

    return None


# Save product in Redis cache for 5 minutes
def cache_product(product_id: int, product_data: dict):
    if redis_client is None:
        return

    redis_client.setex(
        f"product:{product_id}",
        300,
        json.dumps(product_data)
    )

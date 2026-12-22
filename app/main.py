
from fastapi import FastAPI, HTTPException
from redis.exceptions import RedisError

from database.db import get_connection
from app.redis_client import get_cached_product, cache_product

app = FastAPI(
    title="ShopEasy",
    description="E-Commerce SRE Project",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ShopEasy",
        "status": "running",
        "version": "1.0.0"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Get all products from PostgreSQL
@app.get("/products")
def get_products():
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, name, price, description
                FROM products
                ORDER BY id;
            """)

            rows = cursor.fetchall()

            products = [
                {
                    "id": row[0],
                    "name": row[1],
                    "price": float(row[2]),
                    "description": row[3]
                }
                for row in rows
            ]

        return {"products": products}

    finally:
        connection.close()


# Get product by ID using Redis cache
@app.get("/products/{product_id}")
def get_product(product_id: int):

    # Step 1: Check Redis cache
    try:
        cached_product = get_cached_product(product_id)

        if cached_product is not None:
            return {
                **cached_product,
                "cache": "HIT"
            }

    except RedisError:
        pass

    # Step 2: If cache misses, query PostgreSQL
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, price, description
                FROM products
                WHERE id = %s;
                """,
                (product_id,)
            )

            row = cursor.fetchone()

            if row is None:
                raise HTTPException(
                    status_code=404,
                    detail="Product not found"
                )

            product = {
                "id": row[0],
                "name": row[1],
                "price": float(row[2]),
                "description": row[3]
            }

    finally:
        connection.close()

    # Step 3: Save product in Redis cache
    try:
        cache_product(product_id, product)
    except RedisError:
        pass

    # Step 4: Return product from PostgreSQL
    return {
        **product,
        "cache": "MISS"
    }

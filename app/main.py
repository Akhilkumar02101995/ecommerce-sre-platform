
from fastapi import FastAPI, HTTPException
from database.db import get_connection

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


# Get product by ID from PostgreSQL
@app.get("/products/{product_id}")
def get_product(product_id: int):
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

            return {
                "id": row[0],
                "name": row[1],
                "price": float(row[2]),
                "description": row[3]
            }

    finally:
        connection.close()

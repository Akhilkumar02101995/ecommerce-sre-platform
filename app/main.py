
from fastapi import FastAPI

app = FastAPI(
    title="ShopEasy",
    description="E-Commerce SRE Project",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to ShopEasy",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/products")
def get_products():
    return {
        "products": [
            {
                "id": 1,
                "name": "Laptop",
                "price": 55000
            },
            {
                "id": 2,
                "name": "Mobile",
                "price": 25000
            },
            {
                "id": 3,
                "name": "Headphones",
                "price": 2000
            }
        ]
    }


@app.get("/products/{product_id}")
def get_product(product_id: int):
    products = [
        {"id": 1, "name": "Laptop", "price": 55000},
        {"id": 2, "name": "Mobile", "price": 25000},
        {"id": 3, "name": "Headphones", "price": 2000}
    ]

    for product in products:
        if product["id"] == product_id:
            return product

    return {"message": "Product not found"}

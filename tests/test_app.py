
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_products():
    response = client.get("/products")
    assert response.status_code == 200
    assert len(response.json()["products"]) == 3


def test_get_product_by_id():
    response = client.get("/products/1")

    assert response.status_code == 200

    product = response.json()

    assert product["id"] == 1
    assert product["name"] == "Laptop"
    assert product["price"] == 55000.0
    assert product["description"] == "High performance laptop"
    assert product["cache"] in ["HIT", "MISS"]


def test_product_not_found():
    response = client.get("/products/99")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Product not found"
    }

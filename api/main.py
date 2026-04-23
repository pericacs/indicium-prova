from datetime import datetime
from fastapi import FastAPI

app = FastAPI(title="Indicium Mock Sales API")

CUSTOMERS = [
    {"customer_id": 1, "name": "Ana Souza", "city": "São Paulo", "state": "SP"},
    {"customer_id": 2, "name": "Bruno Lima", "city": "Curitiba", "state": "PR"},
]

PRODUCTS = [
    {"product_id": 10, "name": "Notebook", "category": "Eletrônicos", "price": 4500.00},
    {"product_id": 20, "name": "Mouse", "category": "Acessórios", "price": 120.00},
]

ORDERS = [
    {
        "order_id": 1001,
        "customer_id": 1,
        "product_id": 10,
        "quantity": 1,
        "order_date": "2026-04-01",
        "updated_at": "2026-04-01T10:00:00",
    },
    {
        "order_id": 1002,
        "customer_id": 2,
        "product_id": 20,
        "quantity": 2,
        "order_date": "2026-04-02",
        "updated_at": "2026-04-02T11:00:00",
    },
]

@app.get("/health")
def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}

@app.get("/customers")
def get_customers():
    return CUSTOMERS

@app.get("/products")
def get_products():
    return PRODUCTS

@app.get("/orders")
def get_orders():
    return ORDERS
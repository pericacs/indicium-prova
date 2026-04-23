import json
import logging
import os
from datetime import datetime

import psycopg2.extras
import requests

from db import get_connection

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")


def fetch_json(endpoint: str):
    url = f"{API_BASE_URL}{endpoint}"
    logging.info("Chamando endpoint: %s", url)

    response = requests.get(url, timeout=30)

    if response.status_code != 200:
        logging.error("Erro na API: %s - %s", response.status_code, response.text)
        raise SystemExit(1)

    return response.json()


def upsert_customers(conn, customers):
    sql = """
        INSERT INTO bronze.customers_raw (customer_id, payload, extracted_at)
        VALUES (%s, %s, %s)
        ON CONFLICT (customer_id)
        DO UPDATE SET
            payload = EXCLUDED.payload,
            extracted_at = EXCLUDED.extracted_at;
    """

    now = datetime.utcnow()
    rows = [(item["customer_id"], json.dumps(item), now) for item in customers]

    with conn.cursor() as cur:
        psycopg2.extras.execute_batch(cur, sql, rows)

    logging.info("Customers carregados: %s", len(rows))


def upsert_products(conn, products):
    sql = """
        INSERT INTO bronze.products_raw (product_id, payload, extracted_at)
        VALUES (%s, %s, %s)
        ON CONFLICT (product_id)
        DO UPDATE SET
            payload = EXCLUDED.payload,
            extracted_at = EXCLUDED.extracted_at;
    """

    now = datetime.utcnow()
    rows = [(item["product_id"], json.dumps(item), now) for item in products]

    with conn.cursor() as cur:
        psycopg2.extras.execute_batch(cur, sql, rows)

    logging.info("Products carregados: %s", len(rows))


def upsert_orders(conn, orders):
    sql = """
        INSERT INTO bronze.orders_raw (order_id, payload, extracted_at)
        VALUES (%s, %s, %s)
        ON CONFLICT (order_id)
        DO UPDATE SET
            payload = EXCLUDED.payload,
            extracted_at = EXCLUDED.extracted_at;
    """

    now = datetime.utcnow()
    rows = [(item["order_id"], json.dumps(item), now) for item in orders]

    with conn.cursor() as cur:
        psycopg2.extras.execute_batch(cur, sql, rows)

    logging.info("Orders carregados: %s", len(rows))


def main():
    customers = fetch_json("/customers")
    products = fetch_json("/products")
    orders = fetch_json("/orders")

    conn = get_connection()
    conn.autocommit = False

    try:
        upsert_customers(conn, customers)
        upsert_products(conn, products)
        upsert_orders(conn, orders)
        conn.commit()
        logging.info("Carga bronze finalizada com sucesso")
    except Exception as exc:
        conn.rollback()
        logging.exception("Erro na carga bronze: %s", exc)
        raise SystemExit(1)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
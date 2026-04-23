import logging

from db import get_connection

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

CHECKS = [
    {
        "name": "orders_without_customer",
        "sql": """
            SELECT COUNT(*)
            FROM silver.orders o
            LEFT JOIN silver.customers c
                ON o.customer_id = c.customer_id
            WHERE c.customer_id IS NULL;
        """
    },
    {
        "name": "orders_without_product",
        "sql": """
            SELECT COUNT(*)
            FROM silver.orders o
            LEFT JOIN silver.products p
                ON o.product_id = p.product_id
            WHERE p.product_id IS NULL;
        """
    },
    {
        "name": "duplicated_orders",
        "sql": """
            SELECT COUNT(*)
            FROM (
                SELECT order_id
                FROM silver.orders
                GROUP BY order_id
                HAVING COUNT(*) > 1
            ) x;
        """
    },
]


def main():
    conn = get_connection()

    try:
        with conn.cursor() as cur:
            for check in CHECKS:
                cur.execute(check["sql"])
                result = cur.fetchone()[0]

                logging.info("Check %s = %s", check["name"], result)

                if result > 0:
                    logging.error("Quality check failed: %s", check["name"])
                    raise SystemExit(1)

        logging.info("Todos os quality checks passaram com sucesso")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
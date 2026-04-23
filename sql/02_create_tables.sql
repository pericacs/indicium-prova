CREATE TABLE IF NOT EXISTS bronze.customers_raw (
    customer_id INTEGER PRIMARY KEY,
    payload JSONB NOT NULL,
    extracted_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS bronze.products_raw (
    product_id INTEGER PRIMARY KEY,
    payload JSONB NOT NULL,
    extracted_at TIMESTAMP NOT NULL
);

CREATE TABLE IF NOT EXISTS bronze.orders_raw (
    order_id INTEGER PRIMARY KEY,
    payload JSONB NOT NULL,
    extracted_at TIMESTAMP NOT NULL
);
CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold;

DROP TABLE IF EXISTS silver.customers;
CREATE TABLE silver.customers AS
SELECT
    customer_id,
    payload->>'name' AS customer_name,
    payload->>'city' AS city,
    payload->>'state' AS state,
    extracted_at
FROM bronze.customers_raw;

DROP TABLE IF EXISTS silver.products;
CREATE TABLE silver.products AS
SELECT
    product_id,
    payload->>'name' AS product_name,
    payload->>'category' AS category,
    (payload->>'price')::NUMERIC(12,2) AS price,
    extracted_at
FROM bronze.products_raw;

DROP TABLE IF EXISTS silver.orders;
CREATE TABLE silver.orders AS
SELECT
    order_id,
    (payload->>'customer_id')::INTEGER AS customer_id,
    (payload->>'product_id')::INTEGER AS product_id,
    (payload->>'quantity')::INTEGER AS quantity,
    (payload->>'order_date')::DATE AS order_date,
    (payload->>'updated_at')::TIMESTAMP AS updated_at,
    extracted_at
FROM bronze.orders_raw;

DROP TABLE IF EXISTS gold.fact_orders;
CREATE TABLE gold.fact_orders AS
SELECT
    o.order_id,
    o.order_date,
    o.customer_id,
    c.customer_name,
    c.city,
    c.state,
    o.product_id,
    p.product_name,
    p.category,
    o.quantity,
    p.price,
    o.quantity * p.price AS total_amount,
    o.updated_at
FROM silver.orders o
LEFT JOIN silver.customers c
    ON o.customer_id = c.customer_id
LEFT JOIN silver.products p
    ON o.product_id = p.product_id;

DROP TABLE IF EXISTS gold.customer_revenue;
CREATE TABLE gold.customer_revenue AS
SELECT
    customer_id,
    customer_name,
    city,
    state,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(total_amount) AS total_revenue
FROM gold.fact_orders
GROUP BY
    customer_id,
    customer_name,
    city,
    state
ORDER BY total_revenue DESC;

DROP TABLE IF EXISTS gold.product_revenue;
CREATE TABLE gold.product_revenue AS
SELECT
    product_id,
    product_name,
    category,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM gold.fact_orders
GROUP BY
    product_id,
    product_name,
    category
ORDER BY total_revenue DESC;

DROP TABLE IF EXISTS gold.revenue_by_state_category;
CREATE TABLE gold.revenue_by_state_category AS
SELECT
    state,
    category,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM gold.fact_orders
GROUP BY
    state,
    category
ORDER BY total_revenue DESC;
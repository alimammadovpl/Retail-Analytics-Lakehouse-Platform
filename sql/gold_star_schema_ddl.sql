create table if not exists retail_analytics.gold.dim_customers (
    customer_key string not null,
    customer_id string not null,
    email string,
    first_name string,
    last_name string,
    country string,
    loyalty_tier string,
    updated_at timestamp
) using delta;

create table if not exists retail_analytics.gold.dim_products (
    product_key string not null,
    product_id string not null,
    sku string,
    product_name string,
    category string,
    category_slug string,
    brand string,
    list_price decimal(12, 2),
    updated_at timestamp
) using delta;

create table if not exists retail_analytics.gold.fact_orders (
    order_line_key string not null,
    order_id string not null,
    customer_key string,
    product_key string,
    order_date date,
    quantity int,
    unit_price decimal(12, 2),
    gross_revenue decimal(18, 2),
    currency string,
    updated_at timestamp
) using delta
partitioned by (order_date);

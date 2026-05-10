with orders as (
    select * from {{ ref('stg_orders') }}
),

customers as (
    select customer_id, customer_key from {{ ref('dim_customers') }}
),

products as (
    select product_id, product_key from {{ ref('dim_products') }}
)

select
    sha2(concat_ws('||', orders.order_id, orders.product_id), 256) as order_line_key,
    orders.order_id,
    customers.customer_key,
    products.product_key,
    orders.order_date,
    orders.quantity,
    orders.unit_price,
    orders.quantity * orders.unit_price as gross_revenue,
    orders.currency,
    current_timestamp() as updated_at
from orders
left join customers
    on orders.customer_id = customers.customer_id
left join products
    on orders.product_id = products.product_id

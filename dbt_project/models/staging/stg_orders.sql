with source as (
    select * from {{ source('silver', 'silver_orders') }}
)

select
    cast(order_id as string) as order_id,
    cast(customer_id as string) as customer_id,
    cast(product_id as string) as product_id,
    cast(order_date as date) as order_date,
    cast(quantity as int) as quantity,
    cast(unit_price as decimal(12, 2)) as unit_price,
    cast(currency as string) as currency
from source
where order_id is not null

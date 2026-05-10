with source as (
    select * from {{ source('silver', 'silver_products') }}
)

select
    cast(product_id as string) as product_id,
    trim(sku) as sku,
    trim(product_name) as product_name,
    trim(category) as category,
    trim(category_slug) as category_slug,
    trim(brand) as brand,
    cast(list_price as decimal(12, 2)) as list_price
from source
where product_id is not null

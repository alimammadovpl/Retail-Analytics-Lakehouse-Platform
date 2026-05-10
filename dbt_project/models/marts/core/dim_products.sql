select
    sha2(product_id, 256) as product_key,
    product_id,
    sku,
    product_name,
    category,
    category_slug,
    brand,
    list_price,
    current_timestamp() as updated_at
from {{ ref('stg_products') }}

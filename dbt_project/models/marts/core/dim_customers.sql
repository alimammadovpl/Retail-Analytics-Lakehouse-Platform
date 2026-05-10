select
    sha2(customer_id, 256) as customer_key,
    customer_id,
    email,
    first_name,
    last_name,
    country,
    loyalty_tier,
    current_timestamp() as updated_at
from {{ ref('stg_customers') }}

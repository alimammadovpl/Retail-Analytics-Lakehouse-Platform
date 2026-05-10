with source as (
    select * from {{ source('silver', 'silver_customers') }}
)

select
    cast(customer_id as string) as customer_id,
    lower(trim(email)) as email,
    trim(first_name) as first_name,
    trim(last_name) as last_name,
    trim(country) as country,
    trim(loyalty_tier) as loyalty_tier
from source
where customer_id is not null

select *
from {{ ref('fact_orders') }}
where gross_revenue <= 0

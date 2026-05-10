-- Daily revenue trend
select
    order_date,
    sum(gross_revenue) as gross_revenue,
    count(distinct order_id) as orders
from retail_analytics.gold.fact_orders
group by order_date
order by order_date;

-- Revenue by product category
select
    p.category,
    sum(f.gross_revenue) as gross_revenue,
    sum(f.quantity) as units_sold
from retail_analytics.gold.fact_orders f
join retail_analytics.gold.dim_products p
    on f.product_key = p.product_key
group by p.category
order by gross_revenue desc;

-- Loyalty tier performance
select
    c.loyalty_tier,
    count(distinct f.order_id) as orders,
    sum(f.gross_revenue) as gross_revenue
from retail_analytics.gold.fact_orders f
join retail_analytics.gold.dim_customers c
    on f.customer_key = c.customer_key
group by c.loyalty_tier
order by gross_revenue desc;

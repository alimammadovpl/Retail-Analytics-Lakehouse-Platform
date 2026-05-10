from __future__ import annotations

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, current_timestamp, sha2, concat_ws


def build_dim_customers(customers: DataFrame) -> DataFrame:
    return customers.select(
        sha2(col("customer_id"), 256).alias("customer_key"),
        "customer_id",
        "email",
        "first_name",
        "last_name",
        "country",
        "loyalty_tier",
        current_timestamp().alias("updated_at"),
    )


def build_dim_products(products: DataFrame) -> DataFrame:
    return products.select(
        sha2(col("product_id"), 256).alias("product_key"),
        "product_id",
        "sku",
        "product_name",
        "category",
        "category_slug",
        "brand",
        "list_price",
        current_timestamp().alias("updated_at"),
    )


def build_fact_orders(orders: DataFrame, customers: DataFrame, products: DataFrame) -> DataFrame:
    dim_customers = build_dim_customers(customers).select("customer_id", "customer_key")
    dim_products = build_dim_products(products).select("product_id", "product_key")

    return (
        orders.join(dim_customers, "customer_id", "left")
        .join(dim_products, "product_id", "left")
        .select(
            sha2(concat_ws("||", col("order_id"), col("product_id")), 256).alias("order_line_key"),
            "order_id",
            "customer_key",
            "product_key",
            "order_date",
            "quantity",
            "unit_price",
            (col("quantity") * col("unit_price")).alias("gross_revenue"),
            "currency",
            current_timestamp().alias("updated_at"),
        )
    )

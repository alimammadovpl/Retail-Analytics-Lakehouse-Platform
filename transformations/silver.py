from __future__ import annotations

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, lower, regexp_replace, to_date, trim


def clean_orders(df: DataFrame) -> DataFrame:
    return (
        df.select(
            col("order_id").cast("string"),
            col("customer_id").cast("string"),
            col("product_id").cast("string"),
            to_date(col("order_date")).alias("order_date"),
            col("quantity").cast("int"),
            col("unit_price").cast("decimal(12,2)"),
            col("currency").cast("string"),
            col("_ingested_at"),
        )
        .where(col("order_id").isNotNull())
        .where(col("quantity") > 0)
        .dropDuplicates(["order_id"])
    )


def clean_customers(df: DataFrame) -> DataFrame:
    return (
        df.select(
            col("customer_id").cast("string"),
            lower(trim(col("email"))).alias("email"),
            trim(col("first_name")).alias("first_name"),
            trim(col("last_name")).alias("last_name"),
            trim(col("country")).alias("country"),
            trim(col("loyalty_tier")).alias("loyalty_tier"),
            col("_ingested_at"),
        )
        .where(col("customer_id").isNotNull())
        .where(col("email").isNotNull())
        .dropDuplicates(["customer_id"])
    )


def clean_products(df: DataFrame) -> DataFrame:
    return (
        df.select(
            col("product_id").cast("string"),
            trim(col("sku")).alias("sku"),
            trim(col("product_name")).alias("product_name"),
            trim(col("category")).alias("category"),
            regexp_replace(lower(trim(col("category"))), r"[^a-z0-9]+", "_").alias("category_slug"),
            col("brand").cast("string"),
            col("list_price").cast("decimal(12,2)"),
            col("_ingested_at"),
        )
        .where(col("product_id").isNotNull())
        .dropDuplicates(["product_id"])
    )

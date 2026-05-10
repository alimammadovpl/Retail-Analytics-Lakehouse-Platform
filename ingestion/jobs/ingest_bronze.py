from __future__ import annotations

import argparse

from ingestion.readers import add_ingestion_metadata, read_csv, read_json
from utils.config import load_config, table_path
from utils.delta import require_columns, write_delta
from utils.logging import get_logger
from utils.spark import create_spark_session

LOGGER = get_logger(__name__)


def ingest_bronze(config_path: str) -> None:
    config = load_config(config_path)
    spark = create_spark_session(config["app_name"], config["paths"]["warehouse"])
    mode = config.get("write", {}).get("mode", "overwrite")
    partitions = config.get("write", {}).get("partition_by", {})

    LOGGER.info("Starting bronze ingestion")

    orders = add_ingestion_metadata(read_csv(spark, config["paths"]["raw_orders_csv"]), "ecommerce")
    require_columns(
        orders,
        ["order_id", "customer_id", "product_id", "order_date", "quantity", "unit_price"],
        "orders",
    )
    write_delta(
        orders,
        table_path(config, "bronze", config["tables"]["bronze_orders"]),
        mode=mode,
        partition_by=partitions.get("bronze_orders", "").split() or ["order_date"],
    )

    customers = add_ingestion_metadata(read_csv(spark, config["paths"]["raw_customers_csv"]), "crm")
    require_columns(customers, ["customer_id", "email", "first_name", "last_name"], "customers")
    write_delta(customers, table_path(config, "bronze", config["tables"]["bronze_customers"]), mode=mode)

    products = add_ingestion_metadata(read_json(spark, config["paths"]["raw_products_json"]), "catalog")
    require_columns(products, ["product_id", "sku", "product_name", "category"], "products")
    write_delta(products, table_path(config, "bronze", config["tables"]["bronze_products"]), mode=mode)

    LOGGER.info("Bronze ingestion complete")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingest raw retail data into bronze Delta tables.")
    parser.add_argument("--config", default="configs/local.yaml", help="Path to YAML config file.")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    ingest_bronze(args.config)

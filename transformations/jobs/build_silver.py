from __future__ import annotations

import argparse

from transformations.silver import clean_customers, clean_orders, clean_products
from utils.config import load_config, table_path
from utils.delta import read_delta, write_delta
from utils.logging import get_logger
from utils.spark import create_spark_session

LOGGER = get_logger(__name__)


def build_silver(config_path: str) -> None:
    config = load_config(config_path)
    spark = create_spark_session(config["app_name"], config["paths"]["warehouse"])
    mode = config.get("write", {}).get("mode", "overwrite")

    LOGGER.info("Building silver Delta tables")

    orders = read_delta(spark, table_path(config, "bronze", config["tables"]["bronze_orders"]))
    customers = read_delta(spark, table_path(config, "bronze", config["tables"]["bronze_customers"]))
    products = read_delta(spark, table_path(config, "bronze", config["tables"]["bronze_products"]))

    write_delta(clean_orders(orders), table_path(config, "silver", config["tables"]["silver_orders"]), mode=mode)
    write_delta(
        clean_customers(customers),
        table_path(config, "silver", config["tables"]["silver_customers"]),
        mode=mode,
    )
    write_delta(clean_products(products), table_path(config, "silver", config["tables"]["silver_products"]), mode=mode)

    LOGGER.info("Silver build complete")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build silver Delta tables from bronze tables.")
    parser.add_argument("--config", default="configs/local.yaml", help="Path to YAML config file.")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    build_silver(args.config)

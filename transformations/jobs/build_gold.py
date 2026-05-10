from __future__ import annotations

import argparse

from transformations.gold import build_dim_customers, build_dim_products, build_fact_orders
from utils.config import load_config, table_path
from utils.delta import read_delta, write_delta
from utils.logging import get_logger
from utils.spark import create_spark_session

LOGGER = get_logger(__name__)


def build_gold(config_path: str) -> None:
    config = load_config(config_path)
    spark = create_spark_session(config["app_name"], config["paths"]["warehouse"])
    mode = config.get("write", {}).get("mode", "overwrite")
    partitions = config.get("write", {}).get("partition_by", {})

    LOGGER.info("Building gold star schema")

    orders = read_delta(spark, table_path(config, "silver", config["tables"]["silver_orders"]))
    customers = read_delta(spark, table_path(config, "silver", config["tables"]["silver_customers"]))
    products = read_delta(spark, table_path(config, "silver", config["tables"]["silver_products"]))

    write_delta(
        build_dim_customers(customers),
        table_path(config, "gold", config["tables"]["dim_customers"]),
        mode=mode,
    )
    write_delta(build_dim_products(products), table_path(config, "gold", config["tables"]["dim_products"]), mode=mode)
    write_delta(
        build_fact_orders(orders, customers, products),
        table_path(config, "gold", config["tables"]["fact_orders"]),
        mode=mode,
        partition_by=partitions.get("fact_orders", "").split() or ["order_date"],
    )

    LOGGER.info("Gold build complete")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build gold star schema Delta tables.")
    parser.add_argument("--config", default="configs/local.yaml", help="Path to YAML config file.")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    build_gold(args.config)

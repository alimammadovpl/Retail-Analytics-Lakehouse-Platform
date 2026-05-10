from __future__ import annotations

from pyspark.sql import SparkSession


def create_spark_session(app_name: str, warehouse_path: str | None = None) -> SparkSession:
    builder = (
        SparkSession.builder.appName(app_name)
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config(
            "spark.sql.catalog.spark_catalog",
            "org.apache.spark.sql.delta.catalog.DeltaCatalog",
        )
        .config("spark.databricks.delta.schema.autoMerge.enabled", "true")
    )

    if warehouse_path:
        builder = builder.config("spark.sql.warehouse.dir", warehouse_path)

    return builder.getOrCreate()

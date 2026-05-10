from __future__ import annotations

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.functions import current_timestamp, input_file_name, lit


def read_csv(spark: SparkSession, path: str) -> DataFrame:
    return spark.read.option("header", "true").option("inferSchema", "true").csv(path)


def read_json(spark: SparkSession, path: str) -> DataFrame:
    return spark.read.option("multiLine", "true").json(path)


def add_ingestion_metadata(df: DataFrame, source_system: str) -> DataFrame:
    return (
        df.withColumn("_source_system", lit(source_system))
        .withColumn("_source_file", input_file_name())
        .withColumn("_ingested_at", current_timestamp())
    )

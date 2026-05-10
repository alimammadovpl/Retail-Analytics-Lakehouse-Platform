from __future__ import annotations

from typing import Iterable

from pyspark.sql import DataFrame


def require_columns(df: DataFrame, required_columns: Iterable[str], dataset_name: str) -> None:
    missing = sorted(set(required_columns).difference(df.columns))
    if missing:
        raise ValueError(f"{dataset_name} is missing required columns: {', '.join(missing)}")


def write_delta(
    df: DataFrame,
    path: str,
    mode: str = "overwrite",
    partition_by: list[str] | None = None,
) -> None:
    writer = df.write.format("delta").mode(mode).option("overwriteSchema", "true")
    if partition_by:
        writer = writer.partitionBy(*partition_by)
    writer.save(path)


def read_delta(spark, path: str) -> DataFrame:
    return spark.read.format("delta").load(path)

# Databricks notebook source
# MAGIC %md
# MAGIC # Retail Analytics Lakehouse Platform
# MAGIC
# MAGIC This notebook orchestrates the bronze, silver, and gold PySpark jobs for interactive Databricks development.

# COMMAND ----------

dbutils.widgets.text("config_path", "configs/databricks.yaml")
config_path = dbutils.widgets.get("config_path")

# COMMAND ----------

from ingestion.jobs.ingest_bronze import ingest_bronze
from transformations.jobs.build_silver import build_silver
from transformations.jobs.build_gold import build_gold

# COMMAND ----------

ingest_bronze(config_path)
build_silver(config_path)
build_gold(config_path)

# COMMAND ----------

# MAGIC %sql
# MAGIC select *
# MAGIC from retail_analytics.gold.fact_orders
# MAGIC limit 20

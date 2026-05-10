# Retail Analytics Lakehouse Platform

Production-style starter project for a retail/e-commerce analytics lakehouse using Python, PySpark, Databricks, Delta Lake, dbt, and SQL.

## Architecture

The platform follows the medallion architecture:

- **Bronze**: raw CSV and JSON ingestion into Delta tables with ingestion metadata.
- **Silver**: cleaned, typed, deduplicated entities ready for analytics.
- **Gold**: star schema tables for BI and reporting.

Core gold tables:

- `fact_orders`
- `dim_customers`
- `dim_products`

## Project Structure

```text
.
├── configs/                 # Environment and pipeline configuration
├── dashboards/              # BI dashboard specs and SQL queries
├── data/                    # Local sample/raw/checkpoint/warehouse paths
├── dbt_project/             # dbt Databricks project
├── ingestion/               # Bronze ingestion jobs
├── notebooks/               # Databricks notebook starters
├── sql/                     # Databricks SQL DDL and example queries
├── tests/                   # pytest tests
├── transformations/         # Silver and gold PySpark jobs
├── utils/                   # Shared config, logging, Spark, Delta helpers
├── README.md
└── requirements.txt
```

## Quick Start

1. Create a virtual environment and install dependencies.

```bash
pip install -r requirements.txt
```

2. Run the local PySpark pipeline with sample data.

```bash
python -m ingestion.jobs.ingest_bronze --config configs/local.yaml
python -m transformations.jobs.build_silver --config configs/local.yaml
python -m transformations.jobs.build_gold --config configs/local.yaml
```

3. Run tests.

```bash
pytest
```

4. Run dbt from `dbt_project/` after configuring a Databricks profile.

```bash
cd dbt_project
dbt deps
dbt build --target dev
```

## Databricks Deployment Notes

- Upload this repository to Databricks Repos or run it from CI with Databricks Asset Bundles.
- Replace local paths in `configs/databricks.yaml` with Unity Catalog volume or cloud object storage locations.
- Use job tasks for:
  - `python -m ingestion.jobs.ingest_bronze --config configs/databricks.yaml`
  - `python -m transformations.jobs.build_silver --config configs/databricks.yaml`
  - `python -m transformations.jobs.build_gold --config configs/databricks.yaml`
  - `dbt build --project-dir dbt_project --profiles-dir dbt_project`
- Grant permissions on catalog schemas for bronze, silver, gold, and BI users.

## Data Contracts

Expected source files:

- `data/raw/csv/orders.csv`
- `data/raw/csv/customers.csv`
- `data/raw/json/products.json`

The sample files included here are intentionally small and suitable for local smoke tests.

## Quality Gates

- PySpark jobs validate required columns before writing.
- Delta writes use explicit partitioning and merge keys where applicable.
- dbt models include uniqueness and not-null tests on primary keys.
- Star schema measures are derived in gold to keep dashboards stable.

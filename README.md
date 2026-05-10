# Retail Analytics Lakehouse Platform

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-ETL-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-Lakehouse-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-Storage-00ADD8?style=for-the-badge)
![dbt](https://img.shields.io/badge/dbt-Analytics_Engineering-FF694B?style=for-the-badge&logo=dbt&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Modeling-336791?style=for-the-badge)

## Overview

**Retail Analytics Lakehouse Platform** is a production-style data engineering project that demonstrates how raw retail and e-commerce data can be ingested, cleaned, modeled, and served for analytics using a modern lakehouse stack.

The project combines **PySpark**, **Delta Lake**, **Databricks**, **dbt**, and **SQL** to build a complete medallion architecture pipeline from raw CSV/JSON files to BI-ready star schema tables.

It is designed as a portfolio-ready project for data engineering roles, with modular code, environment configs, logging, reusable utilities, dbt models, tests, sample data, SQL assets, and dashboard documentation.

## What This Project Shows

- End-to-end lakehouse pipeline design
- Bronze, silver, and gold medallion architecture
- CSV and JSON ingestion with PySpark
- Delta Lake table creation and partitioned writes
- Data cleaning, typing, deduplication, and validation
- dbt staging and mart models for Databricks
- Star schema modeling for analytics
- Reusable Python utilities for config, Spark, logging, and Delta I/O
- Local development structure that can be adapted to Databricks jobs
- BI/dashboard-ready SQL queries

## Architecture

```text
Raw CSV / JSON Files
        |
        v
+-------------------+
| Bronze Layer       |
| Raw Delta Tables   |
| Ingestion Metadata |
+-------------------+
        |
        v
+-------------------+
| Silver Layer       |
| Cleaned Entities   |
| Typed Data         |
| Deduplicated Rows  |
+-------------------+
        |
        v
+-------------------+
| Gold Layer         |
| Star Schema        |
| BI-Ready Tables    |
+-------------------+
        |
        v
Dashboards / SQL Analytics / dbt Marts
```

## Medallion Layers

| Layer | Purpose | Output |
| --- | --- | --- |
| Bronze | Preserve raw source data with ingestion metadata | Raw Delta tables |
| Silver | Clean, validate, type, and deduplicate records | Analytics-ready entities |
| Gold | Build business-facing dimensional models | Star schema tables |

## Gold Star Schema

The gold layer is modeled for reporting and dashboard use.

```text
                 +----------------+
                 | dim_customers  |
                 +----------------+
                         |
                         |
+---------------+  +-------------+  +--------------+
| dim_products  |--| fact_orders |--| order metrics |
+---------------+  +-------------+  +--------------+
```

Core tables:

- `fact_orders`: order-level fact table with revenue measures
- `dim_customers`: customer dimension with profile and loyalty attributes
- `dim_products`: product dimension with SKU, category, brand, and price attributes

## Tech Stack

| Category | Tools |
| --- | --- |
| Language | Python, SQL |
| Distributed Processing | PySpark |
| Lakehouse Platform | Databricks |
| Storage Format | Delta Lake |
| Analytics Engineering | dbt |
| Testing | pytest, dbt tests |
| Configuration | YAML |

## Project Structure

```text
.
|-- configs/                 # Local and Databricks environment configuration
|-- dashboards/              # Dashboard specs and semantic metric definitions
|-- data/                    # Sample raw files and local lakehouse paths
|-- dbt_project/             # dbt project for staging and mart models
|-- ingestion/               # Bronze ingestion pipelines
|-- notebooks/               # Databricks notebook starter
|-- sql/                     # Schema DDL and dashboard queries
|-- tests/                   # pytest tests
|-- transformations/         # Silver and gold transformation jobs
|-- utils/                   # Shared config, logging, Spark, and Delta utilities
|-- README.md
|-- requirements.txt
`-- pyproject.toml
```

## Pipeline Flow

1. **Ingest**
   - Read orders and customers from CSV
   - Read products from JSON
   - Add ingestion metadata
   - Write raw Delta tables to the bronze layer

2. **Transform**
   - Cast fields into reliable data types
   - Standardize strings and dates
   - Remove invalid records
   - Deduplicate business keys
   - Write clean Delta tables to the silver layer

3. **Model**
   - Create customer and product dimensions
   - Build the orders fact table
   - Calculate revenue measures
   - Serve gold tables for BI and analytics

4. **Validate**
   - Enforce required columns in PySpark jobs
   - Run dbt uniqueness and not-null tests
   - Keep dashboard metrics stable through curated gold models

## Quick Start

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the local PySpark pipeline:

```bash
python -m ingestion.jobs.ingest_bronze --config configs/local.yaml
python -m transformations.jobs.build_silver --config configs/local.yaml
python -m transformations.jobs.build_gold --config configs/local.yaml
```

Run Python tests:

```bash
pytest
```

Run dbt models:

```bash
cd dbt_project
dbt deps
dbt build --target dev
```

## Databricks Deployment

This project can be adapted to Databricks Repos, Databricks Workflows, or CI/CD deployment.

Recommended workflow tasks:

```bash
python -m ingestion.jobs.ingest_bronze --config configs/databricks.yaml
python -m transformations.jobs.build_silver --config configs/databricks.yaml
python -m transformations.jobs.build_gold --config configs/databricks.yaml
dbt build --project-dir dbt_project --profiles-dir dbt_project
```

Before deploying:

- Update `configs/databricks.yaml` with your Unity Catalog, volume, or cloud storage paths.
- Configure `DATABRICKS_HOST`, `DATABRICKS_HTTP_PATH`, and `DATABRICKS_TOKEN`.
- Create the required schemas using `sql/create_schemas.sql`.
- Grant BI users access to the gold schema.

## Source Data

Sample input files are included for local development:

| Dataset | Format | Path |
| --- | --- | --- |
| Orders | CSV | `data/raw/csv/orders.csv` |
| Customers | CSV | `data/raw/csv/customers.csv` |
| Products | JSON | `data/raw/json/products.json` |

## dbt Models

Staging models:

- `stg_orders`
- `stg_customers`
- `stg_products`

Mart models:

- `fact_orders`
- `dim_customers`
- `dim_products`

dbt tests are included for primary keys, required fields, relationships, and positive order revenue.

## Dashboard Layer

The `dashboards/` and `sql/` folders include starter assets for an executive retail dashboard:

- Gross revenue
- Order count
- Average order value
- Revenue by product category
- Revenue by customer loyalty tier
- Daily revenue trend
- Top products and customers

## Quality and Engineering Practices

- Modular Python package structure
- Config-driven pipelines
- Centralized logging
- Reusable Spark and Delta helpers
- Explicit schema and column validation
- dbt tests for model reliability
- Local sample data for smoke testing
- Databricks-ready deployment configuration

## Future Enhancements

- Add streaming ingestion with Auto Loader
- Add SCD Type 2 dimensions
- Add Great Expectations or Deequ data quality checks
- Add Databricks Asset Bundle deployment files
- Add CI workflow for linting, tests, and dbt validation
- Add orchestration with Airflow, Dagster, or Databricks Workflows

## Repository Purpose

This project is built to demonstrate practical data engineering skills in a realistic retail analytics scenario: ingestion, lakehouse design, distributed transformations, dimensional modeling, analytics engineering, and BI enablement.

# Deployment Guide

## Local tests

```bash
python -m pip install -r requirements-test.txt
python -m pytest -q
```

## Azure resources for a full integration environment

Provision separately, using approved naming, networking and identity standards:

1. Resource group and ADLS Gen2 storage account with hierarchical namespace.
2. Azure Data Factory with managed identity and linked services.
3. Azure Event Hubs namespace, event hub and consumer group.
4. Azure Databricks workspace with Unity Catalog.
5. Key Vault and secret scope integration.
6. Log Analytics / Azure Monitor.
7. Optional Power BI workspace and governed semantic model.

## Unity Catalog objects

Example SQL (replace catalog name as needed):

```sql
CREATE SCHEMA IF NOT EXISTS workspace.landing;
CREATE SCHEMA IF NOT EXISTS workspace.bronze;
CREATE SCHEMA IF NOT EXISTS workspace.silver;
CREATE SCHEMA IF NOT EXISTS workspace.gold;
CREATE SCHEMA IF NOT EXISTS workspace.streaming;
CREATE VOLUME IF NOT EXISTS workspace.landing.financial;
CREATE VOLUME IF NOT EXISTS workspace.streaming.checkpoints;
```

Upload `transactions.csv` and `settlements.csv` to `/Volumes/workspace/landing/financial/`.

## Databricks notebook sequence

1. Upload `src/financial_platform/` as workspace files or package it.
2. Update the import path in `02_silver_processing.py`.
3. Run `01_bronze_ingestion.py`.
4. Run `02_silver_processing.py`.
5. Run `03_gold_products.py`.

For Free Edition, use Serverless notebooks for supported Spark logic. Azure Event Hubs connectivity, secrets, private networking and full ADF orchestration require a separately configured Azure environment and may not be available from Free Edition.

## ADF template

The JSON is a starting template only. Create and parameterise linked services and datasets (`ds_financial_source`, `ds_financial_landing`) in your own factory. Validate the exported pipeline JSON in ADF before deployment.

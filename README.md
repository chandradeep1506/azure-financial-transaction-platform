# Azure Financial Transaction Intelligence Platform

An independent reference implementation of a synthetic-data banking transaction platform using Microsoft Azure, Azure Databricks, PySpark, Delta Lake and Event Hubs.

> **Important:** This is a portfolio reference implementation, not a production banking system, certified fraud solution or live cloud deployment. All sample records are fictional.

## Business problems

- Duplicate and replayed payment events
- Invalid transaction records and data-quality failures
- Late and out-of-order events
- Source-to-settlement reconciliation breaks
- Explainable transaction-risk indicators
- Sensitive-data governance, auditability and recovery

## Architecture

```mermaid
flowchart LR
  A[Core banking batch] --> B[ADLS Gen2 landing]
  C[Payment events] --> D[Azure Event Hubs]
  B --> E[ADF orchestration]
  D --> F[Databricks Structured Streaming]
  E --> G[Bronze Delta]
  F --> G
  G --> H[Silver validation and deduplication]
  H --> I[Risk indicators]
  H --> J[Settlement reconciliation]
  I --> K[Gold data products]
  J --> K
  K --> L[Power BI / downstream APIs]
  M[Unity Catalog, Key Vault, RBAC] -. governance .-> G
```

## Planned repository structure

- `architecture/` — architecture overview, decisions and diagrams
- `sample-data/` — synthetic transaction and settlement CSVs
- `src/financial_platform/` — reusable PySpark transformations, risk rules and reconciliation
- `databricks/` — Bronze, Silver and Gold notebooks
- `adf/` — batch pipeline template
- `streaming/` — Event Hubs ingestion pattern
- `governance/` — classification, masking and access model
- `monitoring/` — operational metrics and alerting
- `tests/` — automated transformation tests
- `docs/` — deployment and production-readiness guidance

## Engineering principles

- Assume at-least-once event delivery; implement idempotency using stable event IDs.
- Preserve event time and ingestion time separately.
- Use decimal monetary types and explicit currency codes.
- Quarantine invalid data rather than silently dropping it.
- Treat risk flags as investigation signals, not fraud verdicts.
- Reconcile internal transactions with settlement records as a first-class data product.
- Review schema changes explicitly; never commit credentials.

## Testing

Install `requirements-test.txt` and run:

```bash
python -m pytest -q
```

Local tests do not validate Azure connectivity, ADF execution, Event Hubs authentication, cloud performance or production SLAs.

## Databricks

Upload the synthetic CSV files to a Unity Catalog Volume, then run the notebooks in order:

1. `databricks/01_bronze_ingestion.py`
2. `databricks/02_silver_processing.py`
3. `databricks/03_gold_products.py`

Free Edition can be used for supported serverless Spark logic. Full Azure integrations require separately provisioned Azure resources.

## Scope limitations

This project does not implement payment authorisation, ledger posting, funds movement, AML screening, a validated fraud model or regulatory certification. Cloud integrations remain templates until deployed and tested in an Azure subscription.

See `docs/production-readiness.md` before describing implementation status in a CV or interview.

## License

MIT.

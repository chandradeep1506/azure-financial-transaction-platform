# Azure Financial Transaction Intelligence Platform

An independent, synthetic-data reference implementation for a modern banking transaction data platform on Microsoft Azure and Azure Databricks.

> **Portfolio scope:** architecture and implementation reference, not a production banking system, certified fraud solution, or live cloud deployment. All sample records are fictional. No real customer, account, card, payment, or bank data is included.

## Business problems addressed

- Duplicate and replayed payment events
- Invalid and inconsistent transaction records
- Late-arriving and out-of-order events
- Source-to-settlement reconciliation breaks
- Explainable rule-based transaction risk indicators
- Sensitive-field protection, lineage, auditability and operational recovery
- Reliable batch and streaming ingestion patterns

## Architecture

```mermaid
flowchart LR
  A[Core banking / payment simulators] --> B[ADLS Gen2 landing]
  A2[Payment event simulator] --> C[Azure Event Hubs]
  B --> D[ADF batch ingestion]
  C --> E[Databricks Structured Streaming]
  D --> F[Bronze Delta]
  E --> F
  F --> G[Silver validation and deduplication]
  G --> H[Risk indicators and reconciliation]
  H --> I[Gold Delta / curated data products]
  I --> J[Power BI / downstream APIs]
  K[Unity Catalog, Key Vault, RBAC, audit] -. governance .-> F
  K -. governance .-> G
  K -. governance .-> I
  L[Azure Monitor / job telemetry] -. observability .-> D
  L -. observability .-> E
```

See [`architecture/architecture-overview.md`](architecture/architecture-overview.md) and [`architecture/diagrams/`](architecture/diagrams/).

## Repository layout

```text
.
├── architecture/       # Architecture overview, decisions, Mermaid diagrams
├── sample-data/        # Fictional transaction and settlement CSVs
├── src/financial_platform/
│   ├── schemas.py
│   ├── transformations.py
│   ├── risk_rules.py
│   └── reconciliation.py
├── databricks/         # Notebook-ready batch and streaming examples
├── adf/                # Parameterised ADF pipeline template
├── streaming/          # Event Hubs Kafka-compatible ingestion pattern
├── governance/         # Data classification, masking and access model
├── monitoring/         # Metrics, alerting and recovery guidance
├── tests/              # PySpark transformation tests
└── docs/               # Deployment, operations and production-readiness notes
```

## Quick start: local transformation tests

Requires Python 3.10+, Java compatible with the selected PySpark release, and dependencies in `requirements-test.txt`.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-test.txt
python -m pytest -q
```

The tests exercise transformation logic with synthetic rows. They do **not** validate Azure connectivity, Event Hubs authentication, ADF execution, workspace permissions, cloud performance or production SLAs.

## Databricks execution

1. Upload the files under `sample-data/` to a governed Unity Catalog Volume.
2. Upload `src/financial_platform/` as workspace files or package it as a wheel.
3. Import and run notebooks in `databricks/` in the documented order.
4. Use Serverless-compatible notebook execution in Free Edition for supported Spark logic. Do not deploy the included Azure job/ADF templates to Free Edition.
5. For full Azure integration, configure the Azure resources and identity separately as described in [`docs/deployment-guide.md`](docs/deployment-guide.md).

The notebooks use a configurable catalog and Volume path. Replace placeholders; do not commit credentials.

## Main data products

| Layer | Data product | Purpose |
|---|---|---|
| Bronze | `transactions_raw` | Append-oriented source records with ingestion metadata |
| Silver | `transactions` | Typed, validated and deduplicated transaction events |
| Silver | `transactions_quarantine` | Rejected records and reasons |
| Silver | `transaction_risk_indicators` | Explainable rule flags; not a fraud verdict |
| Silver | `settlement_reconciliation` | Matched, missing and amount-mismatch outcomes |
| Gold | `daily_transaction_metrics` | Daily volume and value by currency/channel/type |
| Gold | `daily_reconciliation_metrics` | Reconciliation control totals |

## Engineering principles

- At-least-once event delivery is assumed; idempotency is implemented at the data layer.
- Event ID is the preferred replay key; transaction ID is a business identifier and may have multiple lifecycle events.
- Event time and ingestion time are both retained.
- Reversals/refunds are not silently treated as duplicates.
- Risk rules are deterministic, transparent demonstration rules and require model/rule governance before real use.
- Monetary values use fixed precision decimal types, not floating-point arithmetic.
- Reconciliation is explicit and produces exceptions for investigation.
- Schema changes are reviewed rather than blindly auto-merged.

## Status and limitations

This repository is a reference implementation. It is not evidence of a deployed or load-tested banking platform. Cloud integrations are templates until deployed and validated in an Azure subscription. See [`docs/production-readiness.md`](docs/production-readiness.md).

## Suggested interview narrative

“I designed an event-driven financial transaction data platform that supports batch and streaming ingestion, replay-safe processing, validation and quarantine, explainable risk indicators, and source-to-settlement reconciliation. The implementation separates raw evidence from curated business data, preserves event and ingestion timestamps, and includes governance and operational recovery considerations.”

## License

MIT. See [`LICENSE`](LICENSE).

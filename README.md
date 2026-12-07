# Azure Financial Transaction Intelligence Platform

[![Python transformation tests](https://github.com/chandradeep1506/azure-financial-transaction-platform/actions/workflows/tests.yml/badge.svg)](https://github.com/chandradeep1506/azure-financial-transaction-platform/actions/workflows/tests.yml)

An independent portfolio reference implementation demonstrating a financial data platform using Microsoft Azure, Azure Databricks, PySpark and Delta Lake.

> **Scope:** All records are fictional and synthetic. This is an architecture/code reference—not a live banking system, payment processor, certified fraud or AML solution, or production deployment. It must not be used for real financial decisions.

## At a glance

| Capability | Demonstrated approach |
|---|---|
| Batch ingestion | ADLS Gen2 landing and Azure Data Factory pipeline template |
| Event ingestion | Azure Event Hubs Kafka-compatible pattern and Structured Streaming example |
| Data architecture | Bronze, Silver and Gold medallion layers on Delta Lake |
| Data quality | Schema casting, required-field/business validation and quarantine |
| Replay protection | Event-level deduplication using stable source event identifiers |
| Reconciliation | Internal transaction-to-settlement matching and exception outcomes |
| Risk indicators | Explainable deterministic demonstration rules |
| Governance | Data classification, access, masking and secret-management guidance |
| CI | GitHub Actions executes the PySpark test suite |

## Business problems addressed

| Common problem | Platform response |
|---|---|
| Duplicate or replayed events | Deduplicate by source event identifier; retain ingestion metadata |
| Invalid source records | Validate fields and values; retain rejected rows with reasons |
| Late/out-of-order events | Preserve event time separately from ingestion time |
| Transaction/settlement breaks | Produce matched and exception reconciliation outcomes |
| Unexplained risk flags | Use transparent rules and reason-oriented outputs |
| Sensitive data exposure | Apply classification, least-privilege access and masking guidance |
| Pipeline delays/failures | Define operational metrics, monitoring and recovery practices |

## Solution architecture

Batch and streaming ingestion converge on a common Delta Lake medallion architecture.

```mermaid
flowchart LR
  A[Core banking / payment source simulators] --> B[ADLS Gen2 landing]
  A2[Payment event simulator] --> C[Azure Event Hubs]
  B --> D[Azure Data Factory]
  C --> E[Databricks Structured Streaming]
  D --> F[Bronze Delta]
  E --> F
  F --> G[Silver validation and deduplication]
  G --> H[Risk indicators and reconciliation]
  H --> I[Gold curated data products]
  I --> J[Analytics / downstream consumers]
  K[Unity Catalog, Key Vault, RBAC, audit] -. governance .-> F
  K -. governance .-> G
  K -. governance .-> I
  L[Monitoring and job telemetry] -. observability .-> D
  L -. observability .-> E
```

Design details:
- [Architecture overview](architecture/architecture-overview.md)
- [Architecture decisions](architecture/architecture-decisions.md)
- [Financial platform diagram](architecture/diagrams/financial-platform.mmd)
- [Reconciliation sequence](architecture/diagrams/reconciliation-sequence.mmd)

## End-to-end data flow

1. **Land:** receive fictional extracts in ADLS Gen2 or events through Event Hubs.
2. **Bronze:** preserve source values and ingestion metadata for traceability and replay.
3. **Silver:** cast and validate records, deduplicate events and route invalid rows to quarantine.
4. **Risk indicators:** evaluate deterministic sample rules, such as high-value and repeated-activity indicators. These are demonstration signals, not fraud conclusions.
5. **Reconcile:** compare posted transactions with settlement records and identify matched or exceptional cases.
6. **Gold:** publish aggregate transaction and reconciliation data products for analytics.

## Repository structure

```text
.
├── .github/workflows/       # Automated PySpark tests
├── adf/pipelines/            # ADF batch pipeline template
├── architecture/             # Overview, decisions and diagrams
├── databricks/               # Bronze, Silver and Gold notebook examples
├── docs/                     # Deployment, reconciliation, risk and readiness
├── governance/               # Data classification and access guidance
├── monitoring/               # Operational metrics and alerting guidance
├── sample-data/              # Fictional transactions and settlements
├── src/financial_platform/   # Transformation, risk and reconciliation logic
├── streaming/                # Event Hubs to Delta example
└── tests/                    # Automated transformation/reconciliation tests
```

## Data products and design principles

| Output | Purpose |
|---|---|
| Bronze transaction records | Source evidence and ingestion metadata |
| Silver validated transactions | Typed, validated and deduplicated records |
| Silver quarantine | Rejected records and validation reasons |
| Risk indicators | Explainable rule-based investigation signals |
| Settlement reconciliation | Matched and exception outcomes |
| Gold transaction metrics | Curated aggregate transaction measures |
| Gold reconciliation metrics | Reconciliation control totals |

- Assume at-least-once event delivery and design processing for replay.
- Use event identifiers for event idempotency; a transaction can have multiple lifecycle events.
- Retain event time and ingestion time.
- Keep reversals and refunds distinct from duplicate events.
- Use fixed-precision decimal values and currency codes.
- Review schema evolution explicitly; quarantine invalid data rather than silently dropping it.

## Run tests locally

Requirements: Python 3.10+ and Java compatible with the PySpark version in `requirements-test.txt`.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
python -m pip install -r requirements-test.txt
python -m pytest -q
```

## Continuous integration

GitHub Actions runs on pushes, pull requests and manual dispatch. It installs Java and Python dependencies, then executes `pytest -q`.

- [View workflow and test history](https://github.com/chandradeep1506/azure-financial-transaction-platform/actions)
- The badge at the top reflects workflow status.

A passing CI run validates the automated tests in the GitHub runner. It does **not** prove Azure connectivity, cloud deployment, streaming throughput, production SLAs or end-to-end integration.

## Databricks and Azure setup

1. Provision Azure resources separately for a full integration environment.
2. Upload the fictional CSVs from `sample-data/` to a governed Unity Catalog Volume.
3. Upload or package `src/financial_platform/` so notebooks can import the reusable logic.
4. Configure catalog, Volume paths, identities and secrets for your environment.
5. Run the notebooks in `databricks/` in the documented order.
6. Create and parameterise ADF linked services and datasets before importing the pipeline template.

See the [deployment guide](docs/deployment-guide.md). Databricks Free Edition can be used for supported Serverless Spark logic; Azure integration templates require separately provisioned Azure services and permissions. Never commit credentials or secret values.

## Engineering documentation

- [Deployment guide](docs/deployment-guide.md)
- [Production-readiness assessment](docs/production-readiness.md)
- [Reconciliation rules](docs/reconciliation-rules.md)
- [Risk rules](docs/risk-rules.md)
- [Data classification and access](governance/data-classification-and-access.md)
- [Operational metrics](monitoring/operational-metrics.md)

## Scope, limitations and responsible use

This project does not implement payment authorisation, ledger posting, funds movement, card-network protocols, AML screening, regulatory reporting certification or a validated fraud model. Risk rules are simple and explainable. Reconciliation uses synthetic fields and simplified matching assumptions; real financial processing requires approved accounting, fee, FX, reversal and settlement rules.

No live Azure resources have been provisioned or validated. ADF and Event Hubs assets are templates/examples until configured and tested in an Azure subscription. No production load, security, disaster-recovery or penetration testing is claimed. Review [Production readiness](docs/production-readiness.md) before adapting any pattern to a real environment.

## Portfolio summary

Demonstrates architecture patterns across batch and streaming ingestion, medallion modelling, data quality, event deduplication, reconciliation, explainable rule indicators, governance, observability and automated testing using fictional financial data.

## License

MIT. See [LICENSE](LICENSE).

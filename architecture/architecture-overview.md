# Architecture Overview

## 1. Context

The platform consolidates transaction events from multiple fictional source systems into governed analytical data products. It is designed around two ingestion modes:

- **Batch:** files and periodic extracts land in ADLS Gen2 and are orchestrated by Azure Data Factory.
- **Streaming:** payment events are published to Azure Event Hubs and consumed through the Kafka-compatible endpoint by Databricks Structured Streaming.

Both paths converge on a Delta Lake medallion design.

## 2. Logical layers

### Landing
Immutable source files and event payload archives. Each delivery should carry a source batch identifier, extraction timestamp and schema version.

### Bronze
Preserves source payload values plus `_source_system`, `_source_file`, `_event_id`, `_ingested_at_utc`, `_ingestion_date` and pipeline run metadata. Bronze is the audit/replay boundary.

### Silver
Applies explicit schema casting, required-field validation, allowed-value checks, monetary constraints, event-ID deduplication and transaction lifecycle handling. Rejected rows are retained with a reason code.

### Risk indicators
Applies transparent demonstration rules such as unusually high value and repeated activity in a short window. A risk flag is an investigation signal, not a fraud determination.

### Reconciliation
Compares internal posted transactions with external settlement records by a stable reference. Outcomes include `MATCHED`, `MISSING_SETTLEMENT`, `AMOUNT_MISMATCH` and `DUPLICATE_SETTLEMENT`.

### Gold
Publishes aggregated, consumer-oriented datasets with control totals and freshness metadata.

## 3. Key architecture choices

- Use Event Hubs for durable event buffering and consumer decoupling.
- Use Delta tables for ACID transactions and replayable processing.
- Use event IDs for idempotency; do not assume transaction IDs are unique across authorisations, captures, reversals and refunds.
- Keep source event time separate from ingestion time to support late-event analysis.
- Use decimal monetary columns with currency codes.
- Quarantine invalid data instead of silently dropping it.
- Keep raw PII out of Gold wherever possible; use tokenised or surrogate customer references.
- Store secrets in Key Vault and use managed identities where supported.

## 4. Non-functional considerations

| Concern | Design response |
|---|---|
| Reliability | Event buffering, checkpoints, retries, replay keys |
| Data correctness | Schema contracts, quality gates, reconciliation |
| Security | Managed identity, RBAC, Key Vault, masking |
| Auditability | Immutable Bronze evidence, run IDs, source metadata |
| Scalability | Partition-aware ingestion, incremental processing |
| Recoverability | Checkpoint and replay procedures, quarantine |
| Cost | Right-sized serverless/job compute, retention policies |
| Observability | Counts, latency, reject ratio, reconciliation breaks |

## 5. Scope boundaries

This project does not implement a payment gateway, card-network protocol, AML decision engine, regulatory reporting certification, or real fraud detection model. It demonstrates data-platform patterns using synthetic records.

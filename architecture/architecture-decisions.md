# Architecture Decision Records

## ADR-001: Medallion storage on Delta Lake
**Decision:** Use Bronze, Silver and Gold Delta tables.
**Reason:** Separate source evidence, validated business records and consumer-ready aggregates.
**Trade-off:** Additional storage and lifecycle management.

## ADR-002: Event ID is the ingestion idempotency key
**Decision:** Use a stable source event identifier for replay protection.
**Reason:** A transaction can have multiple legitimate lifecycle events.
**Trade-off:** Sources without event IDs need a deterministic composite key and a documented collision strategy.

## ADR-003: Preserve event time and ingestion time
**Decision:** Retain both timestamps in UTC.
**Reason:** Supports late-arrival measurement, event-time windows and operational latency analysis.
**Trade-off:** Consumers must understand which timestamp defines a business metric.

## ADR-004: Quarantine invalid records
**Decision:** Store rejected rows with one or more reason codes.
**Reason:** Supports audit, remediation and source-quality feedback.
**Trade-off:** Quarantine retention and sensitive-data access must be governed.

## ADR-005: Reconciliation is a first-class data product
**Decision:** Model settlement matching independently from transaction validation.
**Reason:** A technically valid internal transaction can still be absent or different in settlement.
**Trade-off:** Requires stable references and clear amount/fee/FX matching rules.

## ADR-006: Risk rules are explainable indicators
**Decision:** Start with deterministic rules and explicit reason codes.
**Reason:** Rules are reviewable and testable in a portfolio project.
**Trade-off:** Rules are not a substitute for validated fraud models, human review or regulated controls.

## ADR-007: Explicit schema evolution
**Decision:** Validate incoming schema versions and review contract changes.
**Reason:** Prevents silent field drift from corrupting financial metrics.
**Trade-off:** Requires a controlled schema migration process.

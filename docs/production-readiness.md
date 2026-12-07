# Production Readiness Assessment

## Implemented in this reference repository

- Synthetic transaction and settlement data
- PySpark validation, event deduplication, risk indicators and reconciliation logic
- Batch and streaming ingestion examples
- Medallion data-product design
- Governance, monitoring and operational documentation
- Automated transformation tests

## Not implemented or not validated

- No live Azure resources have been provisioned by this repository.
- No Event Hubs, ADF, ADLS, Key Vault or Cosmos/serving integration has been executed.
- No production-grade fraud model or AML screening is included.
- No payment authorisation, ledger posting or funds movement occurs.
- No regulatory compliance certification is claimed.
- No load, chaos, disaster-recovery or penetration testing has been performed.

## Required before production use

1. Obtain business-approved data contracts and lifecycle semantics.
2. Define canonical identifiers, event ordering and source-specific replay policy.
3. Define currency, FX, fee, reversal and refund accounting rules.
4. Implement schema registry/versioning and compatibility tests.
5. Make quarantine and reconciliation exception workflows replay-safe.
6. Define SLOs, retention, RPO/RTO, capacity and cost budgets.
7. Perform threat modelling, privacy review, access certification and security testing.
8. Validate all controls with risk, compliance, legal and operational stakeholders.
9. Load test with representative volumes and skew.
10. Establish incident ownership, runbooks and recovery drills.

# Operational Metrics and Alerting

## Pipeline metrics

- Input records, accepted records, rejected records and reject ratio
- Duplicate event count
- Event-time to ingestion-time latency
- Streaming input rate, processing rate and backlog/lag
- Reconciliation matched count, missing count, mismatch count and duplicate settlement count
- Table freshness and last successful pipeline run
- Job duration, retries and failure category

## Suggested alerts

| Condition | Severity | Response |
|---|---|---|
| Reject ratio exceeds agreed threshold | High | Pause downstream publication; inspect quarantine and source contract |
| Event stream lag exceeds SLO | High | Check consumer throughput, partition balance and downstream bottlenecks |
| Reconciliation breaks exceed tolerance | Critical | Notify operations; investigate source/settlement delivery and references |
| No expected source delivery | High | Check upstream schedule and ADF trigger |
| Gold data stale | Medium | Check upstream task status and refresh dependencies |

Thresholds must be agreed with business owners. No arbitrary threshold in this reference project should be treated as a banking control.

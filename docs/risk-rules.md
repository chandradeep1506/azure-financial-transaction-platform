# Explainable Risk Indicators

The example applies two deterministic indicators:

1. `HIGH_VALUE`: amount is greater than or equal to a configurable threshold.
2. `HIGH_VELOCITY`: an account has at least a configurable number of events inside a rolling event-time window.

These are intentionally simple engineering examples. They are not validated fraud rules and must not be used to block payments or accuse customers. Production use requires labelled data, false-positive analysis, fairness review, model/rule governance, human escalation and monitoring for drift.

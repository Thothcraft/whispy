# `utils.observability.billing_reconciliation`

<small>`utils/observability/billing_reconciliation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/billing_reconciliation.py)</small>

Bounded counters of drift findings, counted once per comparison run.

**`DRIFT`** = `Counter('omi_billing_reconciliation_drift_total', 'Subscription drift observations (repeated runs can observe the same r`

**`RUNS`** = `Counter('omi_billing_reconciliation_runs_total', 'Completed billing comparison runs.')`


## Functions

### `record_report(report: DriftReport) -> None`

### `export_metrics() -> bytes`

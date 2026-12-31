# `utils.observability.stale_recovery`

<small>`utils/observability/stale_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/stale_recovery.py)</small>

Closed-vocabulary reconnect recovery outcomes; never account/content labels.

**`OUTCOMES`** = `tuple((outcome.value for outcome in StaleRecoveryOutcome))`

**`STALE_RECOVERY_OUTCOME_TOTAL`** = `Counter('omi_stale_recovery_outcome_total', 'Stale reconnect recovery attempts by disposition; accepted means handoff or`


## Functions

### `record_stale_recovery_outcome(outcome: str) -> None`

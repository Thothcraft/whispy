# `utils.other.daily_summary_metrics`

<small>`utils/other/daily_summary_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/daily_summary_metrics.py)</small>

Bounded daily-recap job telemetry, without the API metrics dependency graph.

**`RECIPIENTS`** = `cast(Counter, _collector(Counter, 'omi_daily_summary_recipients_total', 'Daily recap recipient outcomes per cohort pass.`

**`COHORT_COMPLETE`** = `cast(Counter, _collector(Counter, 'omi_daily_summary_cohort_complete_total', 'Daily recap cohort pass completion.', ('ou`

**`RESUMED_COHORT_AGE`** = `cast(Gauge, _collector(Gauge, 'omi_daily_summary_resumed_cohort_age_seconds', 'Age of the saved cohort observed at the s`

**`RECIPIENT_OUTCOMES`** = `('selected', 'generated', 'generated_retry', 'failed', 'timed_out', 'skipped_budget', 'suppressed_existing')`


## Internal functions

### `_collector(kind: type[Counter] | type[Gauge], name: str, description: str, labels: tuple[str, ...] = ()) -> Counter | Gauge`

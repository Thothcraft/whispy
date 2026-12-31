# `utils.lifecycle_metrics`

<small>`utils/lifecycle_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/lifecycle_metrics.py)</small>

Bounded, content-free lifecycle observations; failures never advance freshness.

**`PAGE_LIMIT`** = `1000`

**`COHORT_SECONDS`** = `86400`

**`COHORT_START`** = `datetime(2026, 11, 4, 9, 27, tzinfo=timezone.utc).timestamp()`


## class `PhaseMetrics`

One bounded source, serialized across its supervised refresh callers.

Count is a lower bound when truncated. Age is only for entries in the
configured recent cohort; it never includes historical stock.

### `__init__(self, prefix, labels, *, registry = REGISTRY)`

### `refresh(self, now, sample)`

## Functions

### `seconds(value)`

### `cohort_age(rows, field, now, lookback = COHORT_SECONDS)`

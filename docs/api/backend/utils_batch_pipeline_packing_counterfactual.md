# `utils.batch_pipeline.packing_counterfactual`

<small>`utils/batch_pipeline/packing_counterfactual.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/packing_counterfactual.py)</small>

Observe an ordered metadata prefix after a real lease commits.

**`ENTITLEMENTS`** = `('paid', 'trial', 'exempt', 'free', 'unknown')`

**`AGES`** = `('under_1h', '1h_to_6h', '6h_to_1d', 'over_1d', 'unknown')`

**`_READ_SLOT`** = `BoundedSemaphore(1)`


## class `IntakePacking`

Collect evidence alongside the intake's existing decode and admission.

### `__init__(self, arguments, *, canonical_decode)`

### `note_alias(self, segment)`

### `note(self, segment, unit, proof)`

### `observations(self, *, subscription, protection, policy, priority, release, now, excluded, input_language, language)`

## class `Pack`

Decorators: `dataclass(frozen=True)`

- **`members`** = `int`
- **`seconds`** = `float`
- **`stop`** = `str`

## class `PackingMetrics`

### `__init__(self, registry)`

### `complete(self, observation)`

### `observe(self, store, owner, segment, priority, attempt, when, ceiling, later)`

**Internal methods**

### `_read(self, store, owner, segment, priority, attempt, when, ceiling, submitted, later)`

### `_record(self, rows, segment, priority, attempt, when, ceiling, later)`

## Functions

### `entitlement_class(uid, subscription, release, now)`

### `intake_observations(arguments, bounds, *, subscription, protection, policy, priority, release, now, packable)`

Freeze only bounded telemetry metadata on the original admission write.

### `source_bounds(unit, *, trustworthy)`

### `job_observation(row)`

### `sampled(token, rate)`

### `build_pack(anchor, following, *, when, max_gap, max_seconds, predecessor, capped, later_ready = frozenset())`

## Internal functions

### `_number(value) -> TypeGuard[int | float]`

### `_age_bucket(now, end)`

### `_period(subscription, entitlement, now)`

### `_cohort(observation)`

### `_due(row, when, later_ready)`

### `_gap(previous, following)`

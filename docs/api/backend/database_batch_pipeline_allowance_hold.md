# `database.batch_pipeline_allowance_hold`

<small>`database/batch_pipeline_allowance_hold.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_allowance_hold.py)</small>

Transactional allowance parking for intake, scheduling and migration. No IO at import.

**`STATE`** = `'allowance_held'`

**`OWNERS`** = `'allowance_holds'`

**`SWITCH`** = `'BATCH_ALLOWANCE_PARK_ENABLED'`

**`EXHAUSTED`** = `'allowance_exhausted'`


## class `IntakeRefusal`

Decorators: `dataclass(frozen=True)`

- **`observed_at`** = `float`
- **`owner_fence`** = `tuple[str | None, float | None]`

### `current(self, owner: dict, now: float) -> bool`

## Functions

### `enabled() -> bool`

### `intake_enabled() -> bool`

### `release_fence(owner: dict) -> tuple[str | None, float | None] | None`

### `eligible(job: dict) -> bool`

### `park(tx, job: dict, now: float, *, at_intake: bool = False) -> bool`

Accept a detached retry, or an initial row the scheduler has never enqueued.

### `restore_retry(job: dict, now: float) -> None`

# `database.jobstore.cohort_due_parity`

<small>`database/jobstore/cohort_due_parity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/cohort_due_parity.py)</small>

Bounded sampled-prefix proof for the three Firestore-authoritative due hints.

The primary prefix is complete only within its existing limit. Selected rows
in that prefix must be discoverable; every PG hint must equal its current
selected primary document. Valid hints beyond the primary prefix are allowed.
This is not a claim of whole-backlog coverage or of custody authority.

**`_FIELDS`** = `{'leased': 'lease_until', 'retry': 'available_at', 'result_ready': 'enqueued_at'}`


## Functions

### `compare_sampled_due(primary, shadow, args: tuple, kwargs: dict, budget_s: float) -> str`

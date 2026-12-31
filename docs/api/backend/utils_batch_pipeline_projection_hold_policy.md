# `utils.batch_pipeline.projection_hold_policy`

<small>`utils/batch_pipeline/projection_hold_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_hold_policy.py)</small>

Classify writer waits from capture age, retaining terminal assignment fences.

**`AWAITING_WRITER_AGE_SECONDS`** = `6 * 3600.0`

**`PROJECTION_TERMINAL_CONFLICTS`** = `frozenset({SyncAssignmentConflictReason.RECORD_TARGET_DISCARDED, SyncAssignmentConflictReason.LINEAGE_OWNERSHIP_AMBIGUOU`


## Functions

### `quarantines_assignment_conflict(error: BaseException, job: dict | None, *, now: float | None = None) -> bool`

Structural conflicts hold; recent/unknown writer waits use the retry bound.

A scheduling lane is not evidence that a target writer is hours late.
Discard and ambiguous ownership remain held on every lane.

### `log_conflict_hold(error: SyncAssignmentConflict) -> None`

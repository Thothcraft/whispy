# `utils.sync.failure_reason`

<small>`utils/sync/failure_reason.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/failure_reason.py)</small>

Bounded internal causes for sync persistence and finalize failures.

Every exception in those phases used to surface as the STT ``upstream_error``
outcome, so storage rate limits, Firestore contention and assignment conflicts
read as a vendor fault. Classification uses only the bounded exception class,
never exception text, so it gives the same answer at the segment boundary and
when deferred labels are replayed after a checkpoint.

**`INTERNAL_PHASES`** = `frozenset({'persistence', 'finalize', 'postprocess', 'usage'})`

**`_CLASS_REASONS`** = `{'TooManyRequests': SyncFailureReason.STORAGE_RATE_LIMITED, 'ResourceExhausted': SyncFailureReason.QUOTA_EXHAUSTED, 'Fir`

**`_ERROR_CODES`** = `{SyncFailureReason.STORAGE_RATE_LIMITED: 'sync_storage_rate_limited', SyncFailureReason.FIRESTORE_CONTENTION: 'sync_fire`

**`SYNC_INTERNAL_ERROR_CODES`** = `frozenset(_ERROR_CODES.values()) | {'sync_finalize_failed', 'sync_persistence_failed'}`


## Functions

### `sync_failure_reason(phase: object, failure_class: object) -> SyncFailureReason`

Internal cause for a persistence/finalize failure, ``none`` for every other phase.

### `sync_failure_error_code(reason: SyncFailureReason, phase: str) -> str`

Client-visible job error code; unchanged for the generic internal causes.

### `job_failure_reason(errors: list[str], phase: object, failure_class: object) -> SyncFailureReason`

A job is internal only when no segment error came from an STT provider.

### `stamped_failure_kwargs(error: BaseException) -> dict`

Final-attempt finalize kwargs from the cause the pipeline stamped before a task-mode re-raise.

The Cloud Tasks handler only sees the exception; without the stamp its final
attempt would publish an internal failure as ``upstream_error`` again.

### `outcome_label(outcome_value: str, reason: SyncFailureReason) -> str`

### `persistence_failure_fingerprint(error: BaseException, phase: str, lane: str = 'fresh') -> str | None`

Identify a bounded, classified persistence failure, never an unknown error.

A fingerprint is one strike toward the three-strike / 24-hour pause, never
a permanent verdict. Inspect the full cause chain so an apparent classified
error wrapping a transient transport or Firestore failure cannot record one.
Assignment conflicts strike by reason (``sync_assignment_conflict_strikes``)
so a conflict that can never resolve stops retrying paid work forever.

## Internal functions

### `_provider_typed(failure: object) -> bool`

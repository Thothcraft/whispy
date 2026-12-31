# `utils.conversations.speaker_identity_retry`

<small>`utils/conversations/speaker_identity_retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_identity_retry.py)</small>

Bounded pusher retries that wait asynchronously for first finalization.

**`MAX_LATE_IDENTITY_JOBS`** = `2`

**`MAX_LATE_IDENTITY_CANDIDATES`** = `128`

**`MAX_LATE_IDENTITY_PASSES`** = `8`

**`MAX_LATE_IDENTITY_WAITERS`** = `2`

**`ADMISSION_RECHECK_DELAYS`** = `(5, 15, 30, 60, 120)`

**`COMPLETION_RECHECK_DELAYS`** = `(5, 15, 30, 60, 120)`

**`MAX_QUEUED_UIDS`** = `16`


## class `RetryRound`

Decorators: `dataclass(frozen=True)`

- **`pending`** = `tuple[str, ...]`
- **`attempted`** = `int`

## class `_RetryCohort` *(internal)*

Decorators: `dataclass`

- **`pending`** = `set[str]`
- **`seen`** = `set[str]`
- **`deadline`** = `float`
- **`acquired`** = `bool`
- **`initial_count`** = `int`
- **`current`** = `Optional[Future]`
- **`unresolved`** = `tuple[str, ...]`
- **`carried`** = `tuple[str, ...]`
- **`wake`** = `asyncio.Event`
- **`loop`** = `Optional[asyncio.AbstractEventLoop]`

## Functions

### `schedule_completed_identity_retries(uid: str, conversation_ids: Iterable[str]) -> bool`

Two active batches plus two bounded, ID-only admission waiters.

Waiters read no conversations/audio and borrow no executor thread. Each
admitted batch retains the existing 128-candidate and eight-pass ceilings.
Overlapping submissions coalesce across both active and waiting work.

## Internal functions

### `_retry_batch(uid: str, conversation_ids: tuple[str, ...], *, remaining_passes: int = MAX_LATE_IDENTITY_PASSES) -> RetryRound`

### `_wait_for_admission(uid: str, candidates: tuple[str, ...]) -> None`

### `_start_batch(uid: str, candidates: tuple[str, ...]) -> None`

Caller owns one active slot and has registered the candidate keys.

### `_schedule_coalesced(uid: str, conversation_ids: Iterable[str]) -> bool`

### `_release_cohort(uid: str, cohort: _RetryCohort, reason: str) -> None`

### `_signal_cohort(cohort: _RetryCohort) -> None`

### `_wake_oldest_cohort_locked() -> None`

### `_retire_cohort_locked(uid: str, cohort: _RetryCohort) -> None`

### `_try_admit_cohort(cohort: _RetryCohort) -> bool`

### `async _wait_for_cohort_signal(cohort: _RetryCohort, seconds: float) -> bool`

### `async _admit_cohort(cohort: _RetryCohort) -> bool`

### `async _wait_for_coalesced_pending(cohort: _RetryCohort, seconds: float) -> None`

### `async _run_arrivals_before_recheck(uid: str, cohort: _RetryCohort, *, recheck_at: float, remaining_passes: int) -> int`

Arrival wakes run fresh IDs only; the scheduled old-row recheck stays due.

### `async _run_cohort(uid: str, cohort: _RetryCohort) -> None`

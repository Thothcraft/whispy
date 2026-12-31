# `database.monthly_usage_totals`

<small>`database/monthly_usage_totals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/monthly_usage_totals.py)</small>

Atomic monthly usage counters; hourly documents remain the reconciliation source.

Maintenance is unconditional, including while the reader lever is disabled.
Enable readers only after every hourly writer has this contract (see docs).

**`FIELDS`** = `('transcription_seconds', 'words_transcribed', 'insights_gained', 'memories_created', 'speech_seconds')`

**`SCHEMA_VERSION`** = `1`


## class `UsagePublicationRootMissing(DestructiveOperationInProgress)`

Usage must not recreate children after the account root disappears.

## class `UsageBaselineNotReady(ValueError)`

A baseline must be proved from hourly sources, never defaulted to zero.

## Functions

### `publication_fence(user_ref: Any, transaction: Any, *, firestore_client: Any) -> Iterator[None]`

`@contextmanager`

Hold erasure authorities and the user root through aggregate publication.

### `commit_fenced(user_ref: Any, write: Callable[[Any], None], *, firestore_client: Any) -> None`

Retry one bounded source/aggregate commit after fresh authority reads.

The callback must only queue Firestore writes, so retries cannot duplicate
external side effects. Previously unfenced writers pay three point reads.

### `month_ref(user_ref: Any, date: datetime) -> Any`

### `queue_increment(writer: Any, user_ref: Any, date: datetime, update_doc: dict) -> None`

Reuse source transforms and once receipts under the caller's publication fence.

### `queue_invalidation(writer: Any, user_ref: Any, date: datetime) -> None`

Overwrite/reset/delete sources and invalidate their total in ONE commit.

### `read_verified_transcription_seconds(uid: str, now: datetime, *, firestore_client: Any = None) -> float`

`@read_origin('job:free_allowance_watch')`

Read a verified billing baseline without cohort gates, scans, or zero fallbacks.

Observation only: missing/unready projections raise, including new accounts.
This is not a reservation and must not authorize concurrent provider spend.

### `verified_transcription_seconds(data: Any, now: datetime) -> float`

Validate a transaction's billing snapshot without a second, racy read.

### `establish_verified_month(uid: str, date: datetime, *, firestore_client: Any = None) -> None`

Prove a missing/new-month baseline using the existing fenced source scan.

Only a successful complete query can prove a genuine zero. Query errors,
malformed sources, missing roots and invalid epochs remain unavailable.
There is no rollout/cohort gate on this accounting initialization.

### `read_monthly_totals(uid: str, date: datetime, *, firestore_client: Any = None, start_date: datetime | None = None, ready_only: bool = False) -> dict | None`

`@read_origin('job:usage_month_total_read')`

One warm document read, including arbitrary day-cutoff and late updates.

None requests the unchanged hourly query. Redis and reader cohort selection
do not participate in accounting or maintenance. A speculative intake read
uses only an already-verified document and leaves misses to the spend gate.

## Internal functions

### `_epoch() -> str`

### `_numeric_stats(value: Any) -> bool`

### `_ready(data: dict, epoch: str, date: datetime) -> bool`

### `_month_rows(user_ref: Any, date: datetime, transaction: Any) -> Any`

### `_rebuild(transaction: Any, user_ref: Any, date: datetime, epoch: str, *, firestore_client: Any) -> dict | None`

`@firestore.transactional` `@read_origin('job:usage_month_total_rebuild')`

Source scan and publication share a snapshot and conflict with ALL writers.

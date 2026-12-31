# `utils.pusher_record_barrier`

<small>`utils/pusher_record_barrier.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_record_barrier.py)</small>

Session-local drain state backed by persistent capture-level custody.

**`CLOSE_RETRY_BUDGET`** = `3`

**`PRODUCER_PENDING_RETRY_BUDGET`** = `6`

**`CLOSE_RETRY_MAX_SECONDS`** = `60.0`

**`CLOSE_RETRY_MAX_IN_FLIGHT`** = `4`

**`CLOSE_METADATA_DEADLINE_SECONDS`** = `30.0`

**`CLOSE_METADATA_MAX_OUTSTANDING`** = `min(12, max(1, record_barrier_executor._max_workers - max(1, record_barrier_executor._max_workers // 4)))`

**`P`** = `ParamSpec('P')`

**`T`** = `TypeVar('T')`

**`RECORD_CLOSE_ABANDONED`** = `Counter('omi_pusher_record_close_abandoned_total', 'Record close calls with unknown write outcome after their admission `

**`_CLOSE_DEADLINE_COUNTER`** = `RECORD_CLOSE_ABANDONED.labels(reason='deadline')`

**`RECORD_CLOSE_ABANDONED_OUTSTANDING`** = `Gauge('omi_pusher_record_close_abandoned_outstanding', 'Outstanding close metadata calls abandoned at their admission de`

**`RECORD_CLOSE_OUTSTANDING_REFUSALS`** = `Counter('omi_pusher_record_close_outstanding_refusals_total', 'Close metadata admissions refused because the outstanding`

**`RECORD_CLOSE_REFUSALS`** = `Counter('omi_pusher_record_close_refusals_total', 'Close metadata calls refused before any write is submitted', ['reason`

**`_CLOSE_REFUSAL_COUNTERS`** = `{'admission': RECORD_CLOSE_REFUSALS.labels(reason='admission'), 'outstanding': RECORD_CLOSE_REFUSALS.labels(reason='outs`

**`RECORD_BARRIER_FAILURES`** = `Counter('omi_pusher_record_barrier_failures_total', 'Record barrier metadata failures; audio upload continues', ['stage'`

**`RECORD_SEAL_REFUSED`** = `Counter('omi_pusher_record_seal_refused_total', 'Record audio seals refused by persisted custody state', ['reason'])`

**`_SEAL_REFUSAL_COUNTERS`** = `{'producer_pending': RECORD_SEAL_REFUSED.labels(reason='producer_pending'), 'upload_failed': RECORD_SEAL_REFUSED.labels(`


## class `_CloseAdmissionRefused(ExecutorSaturatedError)` *(internal)*

No write was submitted; retry without consuming a write-failure attempt.

## class `_CloseAdmission` *(internal)*

Recycle admission at a deadline while bounding still-running writes.

### `__init__(self)`

### `abandon(self)`

### `completed(self, _future)`

## class `_ProcessRecordTokens` *(internal)*

Bounded recovery hints, never an authority to expire durable producers.

Only held or successfully drained tokens can be recovered by a later
producer. Active sockets retain their fence. No socket is retained here;
eviction forgets a hint without clearing anything in Firestore.
All access is synchronous on the pusher event loop.

### `__init__(self, *, max_tokens = 4096, ttl_seconds = 3600)`

### `mint_order(self)`

### `remember(self, uid, cid, token, *, mint_order = None)`

### `ready(self, uid, cid, token, *, committed = True)`

### `recoverable_before(self, uid, cid, successful_token)`

### `forget(self, uid, cid, token)`

**Internal methods**

### `_prune(self)`

## class `PusherRecordBarrier`

### `__init__(self, uid: str)`

### `retire_close(self, conversation_id: str) -> None`

Forget scheduling state only; never change durable custody proof.

### `async begin_recording(self, conversation_id: str) -> None`

### `async renew_recording(self, conversation_id: str) -> bool`

Frame-bearing receive/projection batches only; no idle socket timer.

### `append_committed(self, conversation_id, *, observed = True)`

A successful durable window/object owns the late-append event.

### `async finish_recording(self, conversation_id: str) -> bool`

Return whether this local drain is settled or its seal retry budget exhausted.

Durable drain owners set keep_close_pending so transient metadata
failure never retires their only retry while this process is alive.

### `forget_evicted_tokens(self, recordings: set[str] | None = None) -> None`

### `evicted_tokens(self) -> set[tuple[str, str]]`

### `async abandon_recordings(self, recordings: set[str] | None = None) -> None`

Called only after the worker AND its executor futures have settled.

### `hold_recording(self, conversation_id: str, *, tail_committed: bool = False) -> None`

Keep the token; only a proven durable tail may later be re-cleared.

### `async fail_recording(self, conversation_id: str) -> None`

**Internal methods**

### `_close_failed(self, conversation_id: str, stage: str) -> bool`

### `_retry_close(self, conversation_id: str) -> bool`

### `async _close_metadata(self, conversation_id: str, fn: Callable[P, T], *args: P.args, **kwargs: P.kwargs) -> T`

### `_forget_lease(self, conversation_id)`

### `_close_admission_refused(self, conversation_id: str) -> bool`

## Functions

### `producer_identity()`

`@lru_cache(maxsize=1)`

## Internal functions

### `_record_failure(stage)`

### `_process_record_tokens()`

`@lru_cache(maxsize=1)`

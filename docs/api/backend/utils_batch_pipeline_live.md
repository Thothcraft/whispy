# `utils.batch_pipeline.live`

<small>`utils/batch_pipeline/live.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/live.py)</small>

Durable live/desktop admission, drained independently of reconciliation.

Capture reserves its route in the existing conversation create. Finalization
registers a privacy-fenced pending job before closing its own durable job. No
Firestore reads are added to audio frames, provisional segments or pusher flush.

**`OWNER`** = `'batch_live_v1'`

**`UPLOAD_GRACE_SECONDS`** = `0`

**`_RETRY_REASONS`** = `frozenset({'audio staging reservation missing or reclaimed', 'capture upload barrier changed during staging', BARRIER_NO`

**`BATCH_LEDGER_OWNERS`** = `frozenset({OWNER, 'batch_sync_v1'})`


## Functions

### `observe_admitted(uid: str, conversation: dict, *, now = None) -> bool`

Fail-open C1 admission: the capture entered the in-flight ledger.

The row is created at the durable admission that gives this capture a batch
owner, so the census gets a denominator row even when the capture never
reaches a later stage. A later repair that admits after the seal already
wrote ``sealed`` keeps that forward stage: the ledger is forward-only and
refuses the rewind. A reconnect or finalizer replay can only produce a
duplicate, a forward refusal, or an illegal-transition refusal; never a
second admission. A deleted capture gets no row, matching the seal's fence.

### `reserve_recording(uid: str, conversation: dict) -> str | None`

Cover captures already in progress at enablement, before legacy admission.

### `register_recording(uid: str, conversation: dict, *, store = None, now = None, transaction = None, server_flags = None, restoring: bool = False) -> bool`

### `retained_record_units(uid, conversation_id, chunks, client, key, *, diagnostics = None, partial = False, decoded_tail = None) -> Generator[tuple[float, float, list[dict[str, Any]]], None, None]`

Bounded one-hour units; earlier retained objects own overlapping frames.

### `async admit_recording(store, pending, *, now = None, provider_outbox_factory = None)`

### `async drain_recordings(store, *, provider_outbox_factory = None, metrics = None) -> bool`

Drain one bounded pass; return whether a full page warrants another.

## Internal functions

### `_retry_reason(error: BaseException) -> str`

# `database.sync_record_wait_cache`

<small>`database/sync_record_wait_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_record_wait_cache.py)</small>

Short Redis memos of registered-record custody waits.

Owns one bounded Redis key per (uid, conversation) whose record is still
waiting on conversation-level state (no record jobs yet, owner reservation
pending). A repeat upload for that conversation inside the window is answered
with the same retryable wait before any file save, archive or decode, so a hot
client loop costs almost nothing. It never pauses the account and never
releases audio: a hit only repeats a 503 that keeps local audio. Redis errors
fail open to the full check (a pure cache miss, no mode change).

Coverage waits use a separate hashed (owner, conversation, WAL identity, record
jobs) key. Only a completed negative comparison writes it, once per its own
300-second TTL; coverage hits never refresh expiry or affect other WALs.

Deterministic decode failures use a third key derived from the same upload
identity. Only a closed set of uploaded-bytes faults writes it, and the answer
stays the existing retryable 503, so no client-visible behaviour changes.

**`RECORD_WAIT_CACHE_SECONDS`** = `30`

**`COVERAGE_WAIT_CACHE_SECONDS`** = `300`

**`DECODE_FAILURE_CACHE_SECONDS`** = `300`

**`_MARKER_TIMEOUT_SECONDS`** = `0.5`


## Functions

### `remember_record_wait(uid: str, conversation_id: str, reason: str) -> None`

### `cached_record_wait(uid: str, conversation_id: str) -> Optional[str]`

### `forget_record_wait(uid: str, conversation_id: str) -> None`

### `claim_gap_fill_marker(record_key: str, wal_key: str, ttl: int) -> bool`

First claim of a (record, WAL) gap fill inside ``ttl``; False on a repeat.

Keys are one-way hashes, never a uid or conversation id. A Redis error
counts as no marker: the gap-fill write is create-only, so a repeat that
gets through is a no-op.

### `cached_coverage_wait(key: str) -> bool`

A negative coverage result only; Redis expiry is the validity boundary.

### `remember_coverage_wait(key: str) -> None`

Write at most once per TTL, including concurrent checks; never slide expiry.

### `cached_decode_failure(key: str) -> bool`

True while this exact upload is known to be undecodable by this decoder.

### `remember_decode_failure(key: str) -> None`

Write at most once per TTL; a repeat inside the window is a no-op.

## Internal functions

### `_path(uid: str, conversation_id: str) -> str`

### `_marker_client()`

A bounded client: a stalled Redis cannot hold the upload past its 503.

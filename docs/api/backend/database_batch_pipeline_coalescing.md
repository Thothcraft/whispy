# `database.batch_pipeline_coalescing`

<small>`database/batch_pipeline_coalescing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_coalescing.py)</small>

Pre-unit custody transactions. No audio or private upload context in rows.

The quota row bounds the entire held queue, not merely one instance. It is
released only after every original member is bound to admitted work (or purge).
Group/member/source writes recheck live authority in their own transaction.

## Functions

### `authorize(tx, row)`

### `enqueue(store, member, key, now)`

Atomic ownership + runnable custody + per-upload nonterminal receipt.

None declines a hold before it owns content. Errors are ambiguous and must
retain the existing retryable response; callers never fall through on error.

### `claim(store, group_id, now, *, producer_enabled, scan = None)`

### `guard(tx, group, now)`

### `release_quota(tx, row)`

### `finish(store, group, targets, now)`

### `due(client, namespace, now, *, producer_enabled, after = None)`

### `scan_position(store, *, scan)`

### `advance_scan(store, epoch, after, *, scan)`

Fair scan progress only; never mutate denied custody or grant processing.

Advance even for a failed page. A stale concurrent scanner cannot move the
cursor backwards; a deleted boundary remains usable as a value cursor.
Empty pages wrap on the next tick. A dark, empty queue creates no row.

### `note_scan(store, *, producer_enabled, scan)`

### `release_for_open(store, uid, job_id, now)`

### `checkpoint_completion(store, intake, result, now, *, completed_at = None)`

Arm replay/metadata TTL only after authoritative group completion.

### `purge_group(client, namespace, group_id, uid, *, fence = None)`

Erasure already fenced the owner; no processing/privacy allow is needed.

Only unlink this owner's group and release its quota atomically. Sources
remain discoverable through the normal erasure outbox until physically gone.

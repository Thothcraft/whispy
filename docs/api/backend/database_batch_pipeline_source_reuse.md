# `database.batch_pipeline_source_reuse`

<small>`database/batch_pipeline_source_reuse.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_source_reuse.py)</small>

Bounded source-result ownership joined to admission and assignment transactions.

Receipts contain no text or raw digests. They never authorize a covered ACK or
WAL release. An alias owns a fresh audio artifact and a protocol-fenced result
marker; only a fenced canonical-loss transition can admit its own audio again.

**`TABLE`** = `'projections'`


## class `SourceReuseUnavailable(ProjectionBlocked)`

A recorded dependency must wait for reuse or its durable paid fallback.

## Functions

### `receipt_id(key)`

### `dependencies(job, receipt = None)`

### `current(tx, item: WorkItem, now: float, *, expected = None, require_artifacts = True) -> dict[str, Any] | None`

Fresh transactional source, generation, deletion, result and accounting proof.

### `lookup(store, item, now)`

### `enqueue_alias(tx, item, now, *, policy, proposal)`

### `prepare(session, transaction)`

Read the single-owner fence before assignment writes, also on old accepted jobs after OFF.

### `claim(session, transaction, receipt)`

### `attach_alias_artifacts(tx, item, proposal)`

Keep every own artifact discoverable from canonical source/output erasure.

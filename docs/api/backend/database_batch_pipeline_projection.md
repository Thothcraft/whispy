# `database.batch_pipeline_projection`

<small>`database/batch_pipeline_projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection.py)</small>

Result-log projection receipts sharing the legacy assignment transaction.

No transcript bodies are copied into scheduler metadata. Durable completion is
separate from the Redis client projection, and can repair a lost Redis reply.

**`_USAGE_PERIOD`** = `re.compile('(\\d{4})-(\\d{2})')`


## class `ProjectionStore`

### `__init__(self, store: FirestoreStore)`

### `client(self)`

`@property`

### `ref(self, table: str, key: str)`

### `mirror_assignment(self, session: Any) -> None`

After an assignment transaction (``assign_sync_conversation``): re-copy the binding's rows, the
owner's watermark and the erased predecessors whose ``expires_at`` it stamped. Never raises.

### `read(self, segment_id: str) -> tuple[dict[str, Any], dict[str, Any], ProjectionBinding]`

### `projection_watermark(self, hashed_owner: str) -> str | None`

### `policy(self, segment_id: str) -> ProjectionPolicy`

### `session(self, segment_id: str, binding: ProjectionBinding, now: float, **part)`

### `ready(self, segment_id: str, binding: ProjectionBinding, now: float, *, part_index = None, policy = None) -> dict`

Acknowledge a replayable post-persist mark; never append again.

### `check(self, session)`

### `settle_deleted_output(self, segment_id, binding, now, receipt, *, part_index = None, policy = None)`

Retire only an already-assigned output, preserving all input speech accounting.

### `retire_async_finish(self, segment_id: str) -> bool`

Classify a legacy async receipt; never change its state or obligation.

The pinned job policy is authoritative. Re-read both documents before
writing so a concurrent completion or policy pin cannot retire sync work.

### `note_head_blocked(self, segment_id: str, now: float, block_type: str) -> bool`

Stamp a bounded-retry chain head's first failure; one write per episode.

``run`` requires a ``@firestore.transactional`` callable. The Projector
once passed a plain function here, so every read failed with
``ValueError('Transaction not in progress')`` and the 24 h head bound
(``projection_blocked_since``) never started.

### `acknowledge(self, segment_id: str, binding: ProjectionBinding, now: float, *, policy = None)`

### `status(self, uid: str, content_id: str) -> dict | None`

### `mark_enrichment(self, segment_id: str, binding: ProjectionBinding, now: float, canonical: str, language: str, *, part_index = None, policy = None)`

### `run(self, operation, *, policy = None)`

### `hold_for_quarantine(self, segment_id: str, binding: ProjectionBinding, now: float, *, policy = None) -> bool`

Stop re-sweeping a persisted sibling; keep ledger/assignment fences intact.

### `completion_entries(self, binding: ProjectionBinding) -> dict[str, dict]`

Read accounting's result rows once to rule out a known-mixed fast attempt.

These are hints only: completion still verifies every sibling in its
authorizing transaction. Stop at the same unready row as accounting.

### `prepare_accounting(self, binding: ProjectionBinding, now: float, *, held: bool = False, result_entries: dict | None = None) -> dict | None`

Resolve usage attribution outside the retryable completion transaction.

``held`` accounts a partial: quarantined siblings without a receipt are
skipped (their eligibility is rechecked in the partial transaction). A
partial ledger already charged its projected speech, so only the
difference is charged again.

### `complete(self, segment_id: str, binding: ProjectionBinding, now: float, accounting: dict | None, *, policy = None) -> dict | None`

Complete only after every bound sibling persisted and marked enrichment.

### `complete_partial(self, binding: ProjectionBinding, now: float, accounting: dict) -> tuple[dict, list[float]] | None`

Terminal partial once every unprojected unit is held with no recovery path left.

Projected siblings are published under the completion's redirect and
privacy fences; held units keep their state, intents and retained audio,
so a reviewed redrive can still recover them and the ordinary completion
then upgrades the row. Usage covers projected speech only. Returns the
result and the durable charge step (previous, committed seconds), the
same on a replay, or None while any sibling can still change or nothing
is held.

**Internal methods**

### `_mirror(self, binding: ProjectionBinding, extra: list[tuple[str, str]] | tuple = ()) -> None`

### `_settle_allowance(self, binding: ProjectionBinding, now: float, accounting: dict, segment_ids) -> None`

Post-billing shadow settlement; replay repairs a lost observer reply.

### `_wake_notes(outbox: FirestoreEnrichmentOutbox, row_id: str, token: str) -> None`

`@staticmethod`

Post-commit notes wake. The due row is durable and the outbox sweep repairs a miss: never raise.

### `_observe_transcription(self, binding: ProjectionBinding, now: float, accounting: dict, result: dict) -> None`

Fail-open C1 transcript-landed write: ``sealed -> transcribed``.

Runs after the durable completion that published this capture's
transcript, on the same event clock (``now``) the completion used. Only a
first completion reaches here: a replay returns an earlier result with
no write, and a source deletion keeps its erasure fence and gets no new
durable row. Speech counters come from the immutable completion summary,
never from a query.

### `_backfill_dispatch() -> dict[str, str] | None`

`@staticmethod`

A backfill unit keeps the backfill queue binding on a new obligation (None: host binding).

### `_visible(self, transaction, binding: ProjectionBinding, receipts, *, source_deleted = False, rows_out = None) -> tuple[list[str], list[str]]`

Earlier receipt IDs can have become bridge donors. Follow the same
server redirects, retaining only visible canonical IDs.

### `_commit_usage(self, transaction, ledger_ref, ledger, binding, accounting, seconds, now) -> None`

Charge projected speech once; a partial's later completion charges only the rest.

## class `_ClientTransaction` *(internal)*

A raw Firestore transaction with the client that owns it, for ``Outbox.enqueue(tx=...)``.

### `__init__(self, client, transaction)`

## Functions

### `usage_stamp(now: datetime, usage_period: Any) -> datetime`

Hour stamp for projection usage: ``now``, backdated into ``usage_period`` only across a rollover.

A cap-hold unit admitted under the owner's funded choice in month M is billed to M even when
projection completes in M+1 (lane 6, Subscription ruling B(a)). The stamp moves only backwards, to
the period's last second, and the hourly doc id/year/month/day/hour all derive from it, so the
month query reads it as M (transcription has no day rollup). Missing or malformed periods keep now.

### `charge_chain(ledger: dict) -> tuple[list[float], list[float | None]]`

A partial ledger's charge boundaries (from 0.0) and each step's commit time.

A step without a recorded time (an unknown age) is never re-issued: its
fair-use once-key may already have expired.

### `extend_chain(steps, times, seconds: float, now: float) -> tuple[list[float], list[float | None]]`

### `assignment_held_without_recovery(job: dict, entry: dict) -> bool`

An assignment-quarantined unit that nothing automatic will change.

The quarantined receipt is replay-fenced and the job is recovery-held: no
sweep reassigns the row and no worker redrive is pending. Only a reviewed
operator redrive (for example after a discarded record is restored) can
move it; until then its committed result and encrypted audio stay put.

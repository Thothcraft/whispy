# `database.batch_pipeline_quarantine_recovery`

<small>`database/batch_pipeline_quarantine_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_quarantine_recovery.py)</small>

Per-unit handoff; ordinary worker tokens and upload ownership never transfer.

**`MISSING_RESULT_DWELL_SECONDS`** = `900`

**`MAX_MISSING_RESULT_RETRIES`** = `1`


## class `RecoveryStore(RecoveryFence)`

- **`server_flags`** = `Any`

### `expire_held(self, segment_id, now)`

### `requeue_quarantined(self, segment_id, now, *, dead_before = None, expected_job = None)`

Operator and nightly entry: retain the content/privacy ownership CAS.

Emit only a committed, newly spent held re-drive. Staging-input repairs
(expected_job) do not consume grants or feed production paging.

### `prepare(self, segment_id, owner_id, now)`

### `claim_wake(self, segment_id, token, now, lease_seconds, *, queue = '', expected_seq = 0)`

Reserve the next delivery wake for a prepared intent.

Scheduling metadata only: it never authorizes a provider call (start()
remains the sole paid-intent fence). Returns the new wake sequence, or
None while a wake is still leased or another sweeper already advanced it
(``expected_seq`` is a compare-and-set on the wake the caller inspected).

### `extend_wake(self, segment_id, token, seq, now, lease_seconds, *, probe_error = False)`

Keep wake ``seq`` leased because its task still exists (or custody is unknown).

### `shorten_wake(self, segment_id, seq, now, rewake_seconds)`

Re-arm sooner after wake ``seq`` was delivered (or failed to enqueue)
and left the intent prepared. Only that same wake is shortened, so a stale
delivery never cuts the lease of a newer outstanding wake.

### `start(self, segment_id, token, now, *, provider = 'legacy_sync', operator_paid_attempt = False, local_silence = False)`

### `observe_vad(self, segment_id, token, seconds)`

A prepared intent can retain measured evidence without authorizing STT.

### `retry_missing_result(self, segment_id, token, now)`

Requeue a words-without-object intent once; fence every old writer.

Called only after an authorized artifact lookup found no result. This
transaction rechecks custody, privacy, ownership, dwell and the receipt.
It never calls a provider or reopens an explicit operator paid attempt.

### `hold_duration_limit(self, segment_id, token, now, *, audio_uri, audio_seconds)`

Retain an impossible independent recovery without starting a paid intent.

### `hold_invalid_manifest(self, segment_id, token, now, *, audio_uri)`

### `hold_input_missing(self, segment_id, token, now, *, audio_uri)`

### `hold_retained_digest_changed(self, segment_id, token, now, *, audio_uri)`

### `start_duration_limited(self, segment_id, token, now, *, audio_uri, audio_seconds, operator_paid_attempt = False)`

Operator take-over of a duration-limited intent: refusal -> running.

The exact mirror of hold_duration_limit: only the never-started guarded
intent that refusal settled, with no provider call, receipt or failure
spent. One fenced transition straight into the running take-over, so a
concurrent sweep cannot re-settle the refusal between reopen and start.
A spent intent never reopens.

### `retry_paid_takeover(self, segment_id, token, now)`

One explicit operator retry, with a new token fencing late writers.

### `settle(self, segment_id, token, now, result_uri = None, *, outcome = 'success', failure = None, measured_held_vad_speech_seconds = None, independent_silence = False, previous_token = None)`

**Internal methods**

### `_hold_unrecoverable_input(self, segment_id, token, now, *, audio_uri, reason)`

Retain an unrecoverable input without starting a paid intent.

failed_held leaves the recovery candidate set, so neither a task retry nor
the sweep re-reads it. No input or unit data is deleted.

## class `SilenceDispositionStore(RecoveryStore)`

Explicit operator-only no-provider intent. The spent STT intent stays intact.

### `__init__(self, store: Any, *, server_flags)`

`server_flags` is the serving role's live settings for an unpinned unit,
or None to refuse it; never this process's environment.

### `prepare_silence(self, segment_id, owner_id, plan_digest, now)`

### `complete_silence(self, segment_id, token, plan_digest, result_uri, now, *, measured_held_vad_speech_seconds = None)`

## Functions

### `has_words_receipt(marker)`

### `expire_input_in_transaction(tx, job, now)`

Use the existing held scan and content/privacy CAS; never delete retained artifacts.

### `expire_held_in_transaction(tx, job, now)`

CAS a dormant compute hold into a retained, reasoned dead letter.

No artifact IO, TTL or conversation write. Callers retain RecoveryStore.checked
and the store's commit-boundary privacy fence. Old rows get a full window.

### `dead_held_candidates(client, namespace, limit = 32, *, after_id = None)`

Only this reason is nightly redriven; historical dead stock is untouched.

### `held_expired_stock(client, namespace)`

### `recovery_candidates(client, namespace: str, owner_id: str | None, limit: int = 10, *, after_id: str | None = None)`

`@read_origin('job:batch_pipeline_quarantine_recovery:recovery_candidates')`

Only unattempted or reconcilable units; failed STT never hot-loops.

### `held_candidates(client, namespace: str, limit: int = 32, *, after_id: str | None = None)`

`@read_origin('job:batch_pipeline_quarantine_recovery:held_candidates')`

Held/failed_held units in document order for the partial scan; eligibility is rechecked per upload.

### `input_expiring_candidates(client, namespace, now, *, after = None)`

`@read_origin('job:batch_pipeline_quarantine_recovery:input_expiring_candidates')`

Two indexed clock streams, each at most 128 snapshots; no legacy backfill.

Legacy enqueue rows and stamped replacements have different expiry anchors.
Advance independent age cursors even over filtered/fenced rows: fresh
replacements in the legacy index must never pin its oldest prefix.

### `cancel_fenced_recovery(store, segment_id)`

Revocation-only write, allowed after privacy rejects ordinary job writes.

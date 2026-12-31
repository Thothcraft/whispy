# `utils.sync.legacy_dark`

<small>`utils/sync/legacy_dark.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/legacy_dark.py)</small>

Legacy-sync kill switch ("legacy dark"): contract (h) of the legacy-retire swarm.

One runtime switch, ``rollout_cohorts/_ramp.envs.<env>.legacy_sync``, moves the
legacy sync lane through ``on`` -> ``draining`` -> ``dark`` without a deploy.
The value is read through ``utils.rollout.runtime_percent.legacy_sync_mode``
(contract (f): 30s TTL, legacy mode fails safe to on on read errors). This module owns what
the legacy call sites do with it:

* ``on``: today's behaviour, byte for byte.
* ``draining``: no new legacy admission and no new sequencer owner. Accepted
  legacy work (running tasks, ``sync_backfill_pending`` entries) finishes.
* ``dark``: as ``draining``, and the sequencer sweep stops claiming.

Fail-safe direction. Any failure to read the mode serves ``on``. While the soak
runs the legacy image, queues and jobs are untouched, so ``on`` is the one-write
rollback (h, "Reversibility window"); a read failure therefore degrades to the
known-good path instead of refusing uploads.

The double-processing fence (h, invariant 4) is decided here from the content
ledger row the batch intake already reads. Call sites only translate the
decision into their response. Nothing in this module logs a uid.

**`LEGACY_QUEUES`** = `('sync-jobs', 'sync-jobs-fresh', 'sync-backfill', 'sync-backfill-fresh')`

**`LEGACY_TRANSCRIPTION_QUEUES`** = `('sync-jobs', 'sync-backfill', 'sync-backfill-fresh')`

**`CLAIM_STALE_SECONDS`** = `2 * 24 * 60 * 60`

**`DARK_RETRY_AFTER_SECONDS`** = `60`

**`ADMISSION_REVALIDATE_SECONDS`** = `60`

**`OMI_LEGACY_SYNC_ADMISSIONS_TOTAL`** = `Counter('omi_legacy_sync_admissions_total', 'New legacy sync jobs created, by bounded reason; flat in draining and dark'`

**`OMI_LEGACY_DARK_ACK_TOTAL`** = `Counter('omi_legacy_dark_ack_total', 'Legacy-owned uploads and sequencer calls answered by the legacy-dark fence', ['rea`

**`OMI_LEGACY_SYNC_MODE`** = `Gauge('omi_legacy_sync_mode', 'Legacy sync mode last served by this process (1 for the active mode)', ['mode'])`

**`OMI_LEGACY_SYNC_MODE_READ_TOTAL`** = `Counter('omi_legacy_sync_mode_read_total', 'Legacy sync mode reads that fell back to on, by bounded source', ['source'])`

**`CENSUS_FIELDS`** = `('sync_backfill_pending', 'sequencer_active_owners', 'redrive_required', 'queue_depth_sync_jobs', 'queue_depth_sync_jobs`

**`DARK_CONFIRMATION_SECONDS`** = `600`


## class `LegacySyncMode(StrEnum)`

- **`ON`** = `'on'`
- **`DRAINING`** = `'draining'`
- **`DARK`** = `'dark'`

## class `LegacyAdmissionReason(StrEnum)`

Why a new legacy job was created (``omi_legacy_sync_admissions_total``).

- **`UNKNOWN`** = `'unknown'`
- **`BATCH_NOT_ENABLED`** = `'batch_not_enabled'`
- **`INTAKE_FALLBACK`** = `'intake_fallback'`
- **`LEGACY_RECORD_OWNER`** = `'legacy_record_owner'`
- **`LEGACY_FRESH`** = `'legacy_fresh'`

## class `LegacyDarkReason(StrEnum)`

Outcomes of the dark fence and sequencer exits (``omi_legacy_dark_ack_total``).

Lane 14 may re-home this enum into ``utils.observability.reasons`` under
``ReasonFamily.LEGACY_DARK``; the values are the contract, not the location.

- **`UNKNOWN`** = `'unknown'`
- **`LEGACY_COMPLETED`** = `'legacy_completed'`
- **`LEGACY_HELD`** = `'legacy_held'`
- **`LEGACY_ACTIVE`** = `'legacy_active'`
- **`LEGACY_ACTIVE_IN_DARK`** = `'legacy_active_in_dark'`
- **`LEGACY_STRANDED`** = `'legacy_stranded'`
- **`LEGACY_STRANDED_ADOPTED`** = `'legacy_stranded_adopted'`
- **`LEGACY_FINAL_PASS_REHOMED`** = `'legacy_final_pass_rehomed'`
- **`LEGACY_CAPPED`** = `'legacy_capped'`
- **`ADMISSION_REFUSED`** = `'admission_refused'`
- **`SEQUENCER_DARK`** = `'sequencer_dark'`
- **`SEQUENCER_REGISTRATION_SKIPPED`** = `'sequencer_registration_skipped'`
- **`SEQUENCER_OWNS_JOB`** = `'sequencer_owns_job'`
- **`SEQUENCER_OWNER_ACTIVE`** = `'sequencer_owner_active'`

## class `LegacyOwnership(StrEnum)`

Who owns a content id according to its ``sync_content_ledger`` row.

- **`NONE`** = `'none'`
- **`BATCH`** = `'batch'`
- **`COMPLETED`** = `'completed'`
- **`HELD`** = `'held'`
- **`ACTIVE`** = `'active'`
- **`CAPPED`** = `'capped'`
- **`STRANDED`** = `'stranded'`

## class `FenceAction(StrEnum)`

- **`LEGACY`** = `'legacy'`
- **`ADMIT_BATCH`** = `'admit_batch'`
- **`ACK`** = `'ack'`
- **`RETRY`** = `'retry'`

## class `FenceDecision`

Decorators: `dataclass(frozen=True)`

- **`action`** = `FenceAction`
- **`reason`** = `Optional[LegacyDarkReason]`
- **`ownership`** = `LegacyOwnership`
- **`job_id`** = `Optional[str]`
- **`result`** = `Optional[Mapping[str, Any]]`
- **`retry_after_seconds`** = `Optional[int]`

## class `DrainCensus`

Aggregate counts only. ``None`` means the read was unavailable (fails closed).

``cap_holds_awaiting_legacy`` counts pending ``stt_cap_holds`` rows and is
informational: it never gates ``dark``. Held rows are retained audio waiting
on the owner's credits (5.3M in prod on 2026-11-01), so they never drain to
zero, and ``dark`` does not strand them: ``cap_hold_recovery`` admits every
eligible hold to batch once legacy is draining/dark, and a hold whose legacy
spend already started finishes on the shared segment core, not on legacy
jobs, queues or the sequencer. Soak gate 4c (cap-hold redrives served by
batch) carries that assurance. The ledger status counts need a
collection-group index prod does not have, so they are informational too.

Decorators: `dataclass(frozen=True)`

- **`observed_at`** = `float`
- **`sync_backfill_pending`** = `Optional[int]`
- **`sequencer_active_owners`** = `Optional[int]`
- **`redrive_required`** = `Optional[int]`
- **`queue_depth_sync_jobs`** = `Optional[int]`
- **`queue_depth_sync_jobs_fresh`** = `Optional[int]`
- **`queue_depth_sync_backfill`** = `Optional[int]`
- **`queue_depth_sync_backfill_fresh`** = `Optional[int]`
- **`legacy_admissions_window`** = `Optional[int]`
- **`cap_holds_awaiting_legacy`** = `Optional[int]`
- **`ledger_processing_legacy`** = `Optional[int]`
- **`ledger_retryable_legacy`** = `Optional[int]`

### `nonzero(self) -> dict[str, Optional[int]]`

Fields that block ``dark``: non-zero or unavailable.

## class `DarkEntryVerdict`

Decorators: `dataclass(frozen=True)`

- **`ready`** = `bool`
- **`blockers`** = `tuple[str, ...]`

## Functions

### `current_mode(uid: str | None = None) -> LegacySyncMode`

The served mode. Never raises; every failure serves ``on``.

### `legacy_admission_allowed(mode: Optional[LegacySyncMode] = None, *, uid: str | None = None) -> bool`

Whether a new legacy job may be created (admission, legacy-fresh, intake fallback).

### `mode_age_seconds(now: Optional[datetime] = None) -> Optional[float]`

Seconds since the served ramp document was last written; None when that is unknown.

A request that read ``on`` just before a flip keeps serving it for the rest
of that request (the mode is read once, from a 30s cache), so a caller that
must not race such a request waits this long after the write.

### `sequencer_registration_allowed(mode: Optional[LegacySyncMode] = None, *, uid: str | None = None) -> bool`

New sequencer owners and the pre-sequencer migration branch exist only in ``on``.

### `sequencer_dispatch_allowed(mode: Optional[LegacySyncMode] = None, *, uid: str | None = None) -> bool`

``draining`` still dispatches accepted ``sync_backfill_pending`` entries; ``dark`` does not.

### `record_legacy_admission(reason: LegacyAdmissionReason | str, mode: Optional[LegacySyncMode] = None) -> None`

Count one new legacy job. A count in ``draining``/``dark`` is a bug (h, invariant 1).

### `record_dark_ack(reason: LegacyDarkReason | str) -> None`

### `classify_ledger_row(row: Optional[Mapping[str, Any]], *, now: Optional[datetime] = None, owner_job_present: Optional[bool] = None) -> LegacyOwnership`

Classify a ``sync_content_ledger`` row the way ``_claim_transaction`` would.

``owner_job_present`` is the Redis legacy job's existence when the caller
knows it; ``False`` makes a fresh processing claim STRANDED (the 24h Redis
expiry before the 48h claim expiry), ``None`` trusts the claim's age.

### `legacy_owner_job_present(row: Optional[Mapping[str, Any]]) -> Optional[bool]`

Whether a processing claim's Redis legacy job still exists, else None.

The same existence check ``claim_sync_content`` makes before re-claiming:
Redis expires at 24h, the ledger claim at 48h, so a fresh-looking claim
whose owner job is gone is stranded (M1 review L10-3). Blocking: call from
the db executor.

### `read_ledger_row(uid: str, content_id: str) -> Optional[Mapping[str, Any]]`

The content's ``sync_content_ledger`` row, or None. Blocking: call from the db executor.

### `fence_decision(row: Optional[Mapping[str, Any]], mode: LegacySyncMode, *, now: Optional[datetime] = None, owner_job_present: Optional[bool] = None, batch_adopts_stranded: bool = False) -> FenceDecision`

Decide what an upload of already-claimed content gets (h, invariant 4).

In ``on`` legacy-owned content keeps today's route (the original claimant
remains the sole authority). In ``draining``/``dark`` no legacy job is
created and nothing legacy owns is re-admitted to batch, except STRANDED
rows: legacy will never finish those, so they are adopted by batch when
the caller supports the ledger takeover (lane 8's intake), and otherwise
answered 409 so the client keeps the audio (invariant 2). A CAPPED row
keeps its repeat-failure pause: 409 for the remaining pause.

### `fence_response(decision: FenceDecision, *, total_files: int, lane: str) -> Optional[JSONResponse]`

Translate an ACK/RETRY decision into the shipped v2 upload contract.

``None`` for LEGACY/ADMIT_BATCH: the caller continues on its own path.
The 409 shapes are the ones shipped clients already follow for the same
content (``utils.sync.admission_responses``); no 503 (invariant 2).

### `admission_refused_response() -> JSONResponse`

The upload path would have created a legacy job in ``draining``/``dark``.

Batch or provider-STT should have taken it (lanes 6 and 8); this is the
invariant-2 backstop: a 409 that keeps the client's audio, never a 503.

### `sequencer_dark_response() -> JSONResponse`

``dark`` sweep and wake: consumed (200) without claiming (h, Sequencer column).

### `dark_entry_verdict(first: DrainCensus, second: DrainCensus) -> DarkEntryVerdict`

``draining`` reached zero, confirmed by two reads >= 10 minutes apart (h).

## Internal functions

### `_label(value: object, enum: type[StrEnum]) -> str`

### `_publish_mode(mode: LegacySyncMode) -> None`

### `_fallback(source: str) -> LegacySyncMode`

### `_as_utc(value: Any) -> Optional[datetime]`

### `_valid_completed(result: Any) -> bool`

### `_valid_held(result: Any) -> bool`

# `utils.sync.final_pass_rehome`

<small>`utils/sync/final_pass_rehome.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/final_pass_rehome.py)</small>

Re-home a conversation stranded on ``legacy_final_pass_v1`` to batch sync.

``record_lane_owner`` decides which pipeline serves a conversation's WAL
uploads. ``legacy_final_pass_v1`` is claimed by the transcription-shadow final
pass (``utils.conversations.transcription_shadow``) and by an ownerless
conversation's first WAL upload while its uid is outside the batch ramp
(``utils.batch_pipeline.live_upload``). Nothing clears it: a completed or dead
final pass leaves it on the conversation for good.

In ``on`` that is harmless, legacy sync still serves the conversation. In
``draining``/``dark`` no legacy job may be created, so every later upload for
such a conversation is acknowledged with the shipped in-progress 409 and the
phone keeps that audio until the owner changes (M3 review; lead ruling
b209a5). This module is the owner change: when no live legacy job holds the
uid, transfer the route to ``batch_sync_v1`` with the same revision-fenced
CAS every other owner transition uses, and let the caller admit the upload
through the unchanged batch intake, so its privacy, binding and predecessor
fences apply as they do to any batch upload.

Blocking helpers: call from the db executor. Nothing here logs a uid.

**`LEGACY_FINAL_PASS_OWNER`** = `'legacy_final_pass_v1'`

**`BATCH_SYNC_OWNER`** = `'batch_sync_v1'`

**`BATCH_OWNERS`** = `frozenset({'batch_live_v1', BATCH_SYNC_OWNER})`

**`FLIP_GRACE_SECONDS`** = `300`


## class `RehomeOutcome(StrEnum)`

- **`REHOMED`** = `'rehomed'`
- **`ELIGIBLE`** = `'eligible'`
- **`ALREADY_BATCH`** = `'already_batch'`
- **`HELD`** = `'held'`
- **`NOT_APPLICABLE`** = `'not_applicable'`

## Functions

### `rehomes_to_batch(outcome: RehomeOutcome) -> bool`

### `live_legacy_jobs(uid: str) -> Optional[int]`

Queued or processing legacy sync jobs for this uid; None when the probe is unavailable.

A legacy job records no conversation id, so the uid's pending index is the
lease: any live job may still write this conversation. Unknown is not zero
(the same fail-safe as ``legacy_dark.legacy_owner_job_present``).

### `rehome_final_pass_owner(uid: str, conversation_id: str, *, firestore_client: Any = None, live_jobs: Optional[Callable[[str], Optional[int]]] = None, apply: bool = True) -> RehomeOutcome`

One revision-fenced attempt to move the conversation's route owner to batch.

Callers decide when: uploads only in ``draining``/``dark`` (``upload_rehome``),
the operator sweep before the ``draining`` flip. ``live_jobs`` is the uid's
live legacy job count (the Redis pending index in-process; the sweep, which
has no Redis, passes a ledger probe); None or non-zero holds. ``apply=False``
stops before the CAS and answers ELIGIBLE. Never two owners: the CAS is the
``claim_record_lane_owner`` the shadow pass and live admission use, so a
final pass claiming concurrently either loses here (HELD; the client retries)
or finds a batch owner and stops, and ``promote_final_pass_if_current``
refuses a batch-owned conversation, so a pass already running cannot promote
over batch's work.

### `upload_rehome(mode: legacy_dark.LegacySyncMode, uid: str, conversation_id: str, *, firestore_client: Any = None, mode_age: Optional[float] = None) -> RehomeOutcome`

The upload-time re-home: only once legacy sync can no longer serve the conversation.

Held for ``FLIP_GRACE_SECONDS`` after the ramp document was last written (an
unknown age holds): a request that read ``on`` just before the flip can still
create a legacy job for this uid after it, and its job is only visible to the
live-job probe once created. Every such request has finished well inside the
grace, so from then on the probe sees every boundary job before any re-home.

# `utils.batch_pipeline.intake`

<small>`utils/batch_pipeline/intake.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/intake.py)</small>

Flagged sync admission. Failures never fall through to the legacy dispatcher.

**`JOB_PREFIX`** = `'bp_'`

**`HELD_REASON_CODE`** = `'batch_unit_held'`

**`SAMPLE_SCAN_SECONDS`** = `600`

**`INTAKE_PROBE_SECONDS`** = `1.0`


## Functions

### `durable_status(store, uid: str, job_id: str) -> dict | None`

### `start_response(status: dict) -> JSONResponse`

### `upload_decoder(uid, device_id, context)`

### `upload_capture_trust(context)`

### `async accept_upload(*, uid: str, job_id: str, content_id: str, paths: list[str], lane: str, recording_age_seconds: float | None, source: str, should_lock: bool, conversation_id: str | None, client_device_id: str | None, client_platform: str | None, byok_enabled: bool = False, intake_context: dict | None = None, record_router = None, decode = None, policy: BatchUnitPolicy | None = None, usage_period: str | None = None, evidence: IntakeRouteEvidence | None = None, repair_job_id: str | None = None, vendor_table: bool = True, release: str | None = None, _coalescing_group: dict | None = None) -> JSONResponse | None`

None preserves a prior legacy receipt; batch outcomes never fall through.

``decode(max_seconds)`` replaces WAL decoding of ``paths`` for server-held audio
(the cap-hold adapter); it must yield the same ``AudioUnit`` shape. ``evidence``
records this request's language-exclusion declines for the caller's intake
outcome counter; declines that follow a prior owner carry no fresh decision.

### `stranded_adopter(observed: dict, *, owner_job_present: bool | None = None)`

admit() ``adopt`` hook: take over only the legacy row we classified, still stranded, unchanged.

``owner_job_present`` is the Redis probe made for ``observed``; the field
match pins the same owner job id, so it still applies inside the CAS.

### `privacy_blocked_response() -> JSONResponse`

### `repair_upload_owner_matches(uid: str, content_id: str, job_id: str) -> bool`

Read-only original-owner proof before archiving or waiving new-upload age.

Admission rechecks this row and every privacy/binding fence transactionally;
this lookup cannot grant a fresh owner, processing, completion or a write.

### `get_durable_job_status(job_id: str, uid: str, *, artifact_retry: bool = False) -> dict | None`

## Internal functions

### `_speech_windows(wav: bytes) -> list[bytes] | None`

All strict-VAD speech of a unit's first SAMPLE_SCAN_SECONDS as 30 s WAVs; None when silent.

The first window is the vendor sample. Further windows cover the rest of the speech, the last
overlapping its predecessor so every window is a full 30 s.

### `_sampled_refusal(target: dict, user: dict, evidence) -> None`

An unsafe, silent, refused-to-legacy or unclassified sample keeps today's legacy route.

### `_next_unit(iterator)`

### `_private_sample_paths(paths: list[str]) -> tuple[str, list[str]]`

Link the caller's uploads under their own names for a decode that may refuse.

WAL decode deletes its inputs; a sampled refusal hands the upload back to legacy,
which must still stage these exact files (else FileNotFoundError -> 503 loop).

### `_open_operator_intent(job: dict) -> bool`

A reviewed redrive/disposition is preparing or running for this unit.

### `_terminally_held(job: dict) -> bool`

The unit's one paid recovery settled without words; nothing automatic follows.

Its encrypted artifacts stay server-side for a reviewed operator redrive, so
a re-upload can neither change the outcome nor add a recovery path.

### `_held_status(jobs: list[dict]) -> tuple[str, str | None] | None`

Terminal or waiting answer for uploads whose failures are all held units.

### `_deleted_conversation_status(ledger: dict, intake: dict, job_id: str) -> dict | None`

### `_only_deleted_total(tx, uid: str, content_id: str) -> int | None`

Total segments of a completed receipt whose only privacy denials are user deletions.

### `_sync_unavailable_response() -> JSONResponse`

Today's single retryable intake answer; every failure path returns exactly this.

### `_decode_failure_key(uid: str, content_id: str, paths: list[str]) -> str | None`

Upload identity only: owner, content hash, file count and total bytes.

``content_id`` already HMACs each basename and the SHA-256 of its bytes, so
this key cannot move to different audio. Neither the key nor its log line
carries a path, file name, uid or id.

### `async _probe_upload_allowance(store, uid, policy, lane, items, source_aliases) -> allowance_hold.IntakeRefusal | None`

Recognize the funded gate's monthly refusal using a verified usage total.

### `async _sample_language_units(iterator, unit_item, store, input_language, uid, target, user, evidence, set_phase) -> tuple[list, dict] | None`

Decide a sampled upload whole before staging, preserving phase and privacy fences.

### `async _coalescing_try_offer(store, artifacts, seed, context, language, policy, eligibility: tuple, arguments: dict, evidence: IntakeRouteEvidence | None) -> JSONResponse | None`

### `async _coalescing_previous(store, previous, public_job_id, group) -> dict`

A reentry owns only this exact held receipt, under its drain lease.

### `_coalescing_generation(group) -> int | None`

### `_coalescing_language(user, target, group) -> tuple[dict, dict]`

### `_coalescing_eligible(group, previous, adopt, provider, sampled, record_origin, decode, repair_job_id, release, usage_period, uid, language, input_language)`

### `async _repair_prior_upload(store, previous: dict, uid: str, content_id: str, paths, repair_job_id: str | None, decode, binding: dict) -> JSONResponse | None`

The original batch owner's missing-span repair; a 409 when the retry is not that upload.

Kept out of ``accept_upload`` so that function stays within the type checker's complexity bound.

### `_repair_owner_matches(ledger: dict, job_id: object) -> bool`

### `_wal_receipt_status(uid: str, job_id: str) -> dict | None`

### `_frozen_language_proof(input_language, decision)`

### `_source_decode_context(context, device, source, locked, record_origin, conversation_id, sampled, group)`

### `async _cached_decode_refusal(uid, content_id, paths, decode)`

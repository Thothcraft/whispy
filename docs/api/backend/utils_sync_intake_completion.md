# `utils.sync.intake_completion`

<small>`utils/sync/intake_completion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/intake_completion.py)</small>

Post-ingest boundary for one sync segment: enroll, store audio, finish.

process_segment hands the real store/finish callbacks in from its module
globals so existing monkeypatches keep working; this helper only decides
whether the intake wrote anything. A transient repeat-only intake is
acknowledged without new enrollment, audio storage or enrichment — except
when it provably completes previously admitted sync work (a sync-scoped
exact retry), where existing debt still enrolls and finishes. Transient
markers never escape into persistence or receipts.

## Functions

### `log_sync_lineage_created(observation: dict) -> None`

One id-free gate-3 observation after a successful assignment commit.

### `log_assignment_observations(conversation: dict, *, lineage_eligible: bool) -> None`

Consume only the successful assignment result, before external effects.

### `log_append_observations(conversation: dict) -> None`

Consume transient append/stamp markers once, only after commit.

### `acknowledge_processed_segment(deferred_outcome: Optional[dict], *, provider: str, model: str, lane: str, job_id: Optional[str], segment_key: Optional[str], attempt_ref: Optional[str], set_outcome: Callable, record_outcome: Callable) -> None`

Commit the success outcome to the deferred checkpoint or job ledger.

### `apply_capture_evidence_dark_write(incoming: dict, source_position_map: Optional[tuple[dict, int]], transcript_segments: list) -> None`

Populate ``incoming['capture_evidence']`` from the pre-ingest receipts.

### `record_capture_evidence_metric(incoming: dict) -> None`

Emit the post-ingest envelope metric for a dark-written capture receipt.

### `log_sync_lineage_append(stats: dict, existing_completion: bool = False) -> None`

One bounded, id-free line per observed live append or repeat ack.

### `log_sync_lineage_stamp_append(span_delta_bucket: str) -> None`

Dedupe-off lineage observability: one bounded token, no dedupe markers.

### `log_sync_lineage_stamp_gap_refused() -> None`

Both legacy and batch projection report a committed stamp-gap reroute.

### `complete_sync_intake(*, uid: str, assigned: dict, created: bool, survivors: list, response: dict, lock: threading.Lock, language: Optional[str], audio_enabled: bool, store_audio: Callable[[str], None], finish: Callable, mark_finalize: Callable[[], None], acknowledge: Callable[[], None], attach_episode: Optional[Callable[[str, str, dict], str]] = None) -> str`

Enroll the intake result, store audio, run enrichment and log telemetry.

Returns the canonical conversation id. The ``assigned`` row is consumed:
transient ``_sync_lineage_*`` markers are popped here and never reach
``finish`` or the response. ``store_audio`` receives the canonical id and
decides itself whether anything is uploaded; ``mark_finalize`` and
``acknowledge`` keep the caller's phase and outcome bookkeeping order.
``attach_episode``, when handed in, joins the landed row to the live
episode covering it before anything downstream can fail; it never raises
and never changes the intake result.

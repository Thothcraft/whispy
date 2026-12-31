# `utils.sync.recording_lineage`

<small>`utils/sync/recording_lineage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/recording_lineage.py)</small>

Bind each segment of a safety-WAL upload to its live rollover generation.

One phone recording (origin id R, the ``client_conversation_id`` it sent to
``/v4/listen``) becomes many live conversations: every silence rollover mints a
new server recording id and row. The phone tags all WALs with R, and a batch of
WALs can straddle several generations. Resolving the whole batch against rows
whose recording id equals R (``recording_session_target``) therefore matched
only the first generation, dropped the phone's stamp on a miss, and created a
second, sync-owned conversation for speech live had already captured.

Here every VAD segment is bound on its own, against every generation of R
(``external_data.recording_origin_id == R``, plus the row bound to R itself for
generations created before that stamp existed). A generation binds only when
it is the unique canonical row whose interval holds the segment: strictly
first, then with the bounded edge allowance of ``recording_session_target``
(overlapping it, starting at most 5 s before it and ending at most 60 s after
its last word). Smart-merge donor tombstones stay
in the lineage and canonicalize to their survivor. When several matches
canonicalize differently there is no reliable local clock ordering, so under
the safe-overlap gate the segment stays unbound with the ``ambiguous_pending``
token unless the phone's stamp names exactly one compatible canonical; without the
gate, or with no unique generation and no overlap, the segment keeps the
phone's stamp if it has one (the pre-#19424 behavior) and otherwise stays
unbound for temporal assignment, which never adopts live rows. A different
unique generation overrides the stamp.

The plan is a pure function of the lineage rows, the segment spans and the
stamp, so a retried job binds its remaining segments the same way against the
same rows. Any lookup or planning error fails open to that fallback; it never
fails the sync job by itself.

**`GENERATION_LIMIT`** = `8`

**`ORIGIN_ROW_LIMIT`** = `5`

**`OUTCOMES`** = `('bound', 'split_across_generations', 'stamp_overridden', 'stamp_fallback', 'no_rows', 'truncated', 'interval_miss', 'lo`

**`S1_REFUSAL_REASONS`** = `('no_claims', 'parse_failed', 'count_mismatch', 'filename_mismatch', 'not_admitted')`

**`S1_STAGES`** = `('http_boundary', 'intake', 'batch_projection', 'coordinator')`

**`_PENDING_ENRICHMENT`** = `'lineage_enrichment_pending'`


## class `_Generation` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`id`** = `str`
- **`start`** = `float`
- **`end`** = `float`
- **`canonical`** = `str`
- **`deleted`** = `bool`
- **`discarded`** = `bool`
- **`evidence`** = `Any`

## class `LineagePlan`

Decorators: `dataclass`

- **`targets`** = `dict[str, Optional[str]]`
- **`outcome`** = `str`
- **`reason`** = `str`
- **`counts`** = `dict[str, int]`
- **`generations`** = `int`
- **`rows`** = `int`
- **`degraded`** = `bool`
- **`filter_counts`** = `dict[str, int]`
- **`binding_reasons`** = `dict[str, str]`
- **`id_probe`** = `str`

## Functions

### `emit_s1_refusal(reason: str, *, stage: str = 'intake', claim_count: Optional[int] = None, file_count: Optional[int] = None) -> None`

One bounded s1_refused outcome per refused validation check; no ids, names or claim content.

### `parse_s1_upload_claims(value: Optional[str], filenames: Sequence[str]) -> dict[str, dict]`

HTTP parsing, with a content-free diagnostic for a supplied invalid header.

Downstream validation still sees the parser's empty mapping and may report
no_claims at its own stage; stage counts measure checks, not unique uploads.

### `emit_s1_mapping_refusal(mapped_count: int, wav_count: int) -> None`

Coordinator refused incomplete decoded position maps for surviving WAVs.

### `lineage_resolution_requested(uid: Optional[str], recording_session_id: Optional[str], audio_start_seconds: Optional[float], audio_end_seconds: Optional[float], *, job_id: Optional[str] = None, capture_evidence_claims: Optional[Mapping] = None, filenames: Sequence[str] = (), stage: str = 'intake') -> bool`

True when this upload binds per segment; otherwise records why for eligible uploads.

Eligibility is exactly the population the whole-batch resolver serves:
a recording id plus both audio bounds. The kill switch wins (``disabled``);
with it on, a uid outside ``SYNC_LINEAGE_RESOLVE_UID_ALLOWLIST`` records
``not_allowlisted`` and takes the same whole-batch path as the kill switch.
That decision line carries no job reference, so it names no user or row.

### `merge_lineage_partial_results(*partials: dict) -> dict`

### `restore_lineage_enrichment_intent(response: dict, partial: dict, requested: bool, language: str) -> None`

### `lineage_partial_result(response: dict, active_for_uid: bool) -> dict`

### `ambiguous_binding_pending(uid: Optional[str], binding: Optional[str]) -> bool`

The pending overlap token, live only where safe overlap handling is active.

### `select_segment_targets(rows: Sequence[Mapping[str, Any]], origin_id: str, spans: Mapping[str, tuple[float, float]], *, stamped_target: Optional[str], source: Any, client_device_id: Optional[str], is_locked: bool, truncated_before: Optional[float] = None, lookup_failed: bool = False, safe_overlap: Optional[bool] = None, segment_source_maps: Optional[Mapping[str, Any]] = None) -> LineagePlan`

Pure per-segment plan: unique generation or stamp-disambiguated overlap, else the stamp or unbound.

### `load_lineage(uid: str, origin_id: str, started_before: datetime, firestore_client: Any, finished_after: datetime, *, include_capture_evidence: bool = False) -> tuple[list[dict[str, Any]], Optional[float], bool]`

Public read seam for consumers of the bounded lineage lookup (e.g. WAL audio coverage).

### `resolve_segment_targets(uid: str, origin_id: str, spans: Mapping[str, tuple[float, float]], *, stamped_target: Optional[str], source: Any, client_device_id: Optional[str], is_locked: bool, job_id: Optional[str] = None, firestore_client: Any = None, binding_reasons: Optional[dict] = None, segment_source_maps: Optional[Mapping[str, Any]] = None) -> dict[str, Optional[str]]`

Per-segment explicit targets; blocking (one bounded indexed query, sometimes two).

### `plan_segment_targets(segment_list: Sequence[str], timestamp_of: Any, duration_of: Any, uid: str, origin_id: str, stamped_target: Optional[str], source: Any, client_device_id: Optional[str], is_locked: bool, job_id: Optional[str], binding_reasons: Optional[dict], *, segment_source_maps: Optional[Mapping[str, Any]] = None, capture_time_offset: float = 0.0) -> dict[str, Optional[str]]`

Blocking span construction plus per-segment lineage resolution for one upload.

``timestamp_of``/``duration_of`` are the caller's WAV clock functions; the
``binding_reasons`` dict collects each segment's binding token. A segment
left ``ambiguous_pending`` gets up to three local rechecks against a fresh
lineage read — newly visible metadata can decide it — then keeps the token
for the existing failed-segment/re-upload path. A key proven pending in any
pass keeps the token unless a later pass binds it; a degraded or ordinary
miss cannot silently revert it to the stamp or temporal path.

``capture_time_offset`` is the request-wide server-clock offset for skewed
captures: span values (and the lineage query bounds they derive) shift by
it so comparisons land on the server-clock stored rows, while the span
keys keep the raw capture-clock segment identity.

### `fallback_segment_targets(keys: Sequence[str], stamped_target: Optional[str], *, job_id: Optional[str] = None, binding_reasons: Optional[dict] = None) -> dict[str, Optional[str]]`

Fail-open at the coordinator boundary, including span/executor failures.

## Internal functions

### `_warning(message: str, *args: Any) -> None`

### `_s1_count_bucket(count: Optional[int]) -> str`

### `_s1_claims_complete(capture_evidence_claims: Optional[Mapping], filenames: Sequence[str]) -> bool`

Complete validated S1 metadata for the exact uploaded basename set.

### `_s1_refusal_reason(capture_evidence_claims: object, filenames: Sequence[str]) -> str`

Bounded reason for a false S1 gate; never raises and never leaks claim content.

Claims rejected at the upload HTTP boundary arrive here as ``{}`` — the
queued shape does not carry the earlier refusal, so those classify as
``no_claims`` rather than the original parse failure.

### `_chain_end(row_id: str, redirects: Mapping[str, str]) -> str`

### `_generations(rows: Sequence[Mapping[str, Any]], origin_id: str, *, source: Any, client_device_id: Optional[str], is_locked: bool, diagnostics: Optional[dict[str, int]] = None) -> list[_Generation]`

Provenance-compatible generations of ``origin_id`` with valid intervals.

``diagnostics`` receives truthful (uncapped) stage counts: the shared
classifier's first exclusion per row, plus ``unstamped_origin`` for rows
that predate the origin stamp but may still match through the legacy
session id. Emission caps each count separately.

### `_unique(matches: list[_Generation]) -> Optional[str]`

The explicit target for matches that all canonicalize to one row, else None.

### `_visible_canonicals(matches: list[_Generation]) -> set[str]`

Canonicals established by a visible covering row inside this pass's matches.

Only a row that IS its canonical — present, not deleted, not discarded —
proves the canonical has a live surface competing for the segment. A donor
redirect or a canonical id not matched this pass establishes nothing.

### `_decide_overlap(matches: list[_Generation], stamp: Optional[str], start: float, end: float, source_position_map: Any) -> tuple[Optional[str], bool]`

Safe-overlap tiebreak inside one pass's multi-canonical match set.

The stamp can only choose among canonicals a visible covering row proves;
a hidden (discarded or donor-only) canonical never wins against visible
covering rows. Failing the stamp, exactly one canonical backed by a
validated committed live run covering or exactly adjoining the segment's
source coordinates wins; failing that, exactly one visible canonical
wins regardless of frame evidence. Anything else stays undecidable.

### `_bind(generations: list[_Generation], start: float, end: float, *, stamp: Optional[str] = None, safe_overlap: bool = False, source_position_map: Any = None) -> tuple[Optional[str], bool]`

The explicit target, plus whether several distinct canonicals stayed undecidable.

### `_load_lineage(uid: str, origin_id: str, started_before: datetime, firestore_client: Any, finished_after: datetime, *, on_module: Any = None, include_capture_evidence: bool = False) -> tuple[list[dict[str, Any]], Optional[float], bool]`

Lineage rows, an incomplete-overlap marker, and whether the lookup degraded.

### `_id_probe(lineage_db: Any, uid: str, origin_id: str, *, source: Any, client_device_id: Optional[str], is_locked: bool, firestore_client: Any) -> str`

One metadata-only read of the document whose id is the recording origin.

Diagnostic only: the token explains the observable state of that row; it
never becomes a target and never changes the plan's outcome.

### `_emit(plan: LineagePlan, job_id: Optional[str], diagnostics: Optional[bool] = None) -> None`

One bounded metric and log line per decision; never ids, uids or transcript text.

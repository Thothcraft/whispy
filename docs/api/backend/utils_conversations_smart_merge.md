# `utils.conversations.smart_merge`

<small>`utils/conversations/smart_merge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/smart_merge.py)</small>

Fold a finished pendant conversation into the preceding one when Jev says same occasion.

Live capture splits on two minutes of silence, so one evening can become seven
rows. The default-on pre-notes boundary calls ``absorb_before_notes`` after
relevance admission. Rollback calls ``smart_merge_step`` behind the durable
fanout claim. Neither path runs an absorbed conversation's derived effects.
Modes (``CONVERSATION_SMART_MERGE_MODE``; unset or blank means ``merge``, an
unrecognized value means ``off``):

- ``off``: no reads, no model call, no writes.
- ``shadow``: pick the candidate predecessor (P), ask Jev, store the decision
  record on N and emit metrics; never merge.
- ``merge``: as shadow, and at ``p_same >= MERGE_THRESHOLD`` absorb N into P:
  P keeps its id and gains N's transcript; N becomes a redirect tombstone
  (``database/smart_merge.py``); N's derived effects never run; P is refreshed
  through a bounded durable quiet window (``ProcessingTrigger.SMART_MERGE``).
  Raw survivors retain ``SYNC_UPDATE`` relevance on their first full run.

Fail-open: before the absorb commits, any error, timeout or missing answer
keeps N separate and its finalization continues unchanged. After the absorb
commits, N is a donor: cleanup and refresh failures raise
``SmartMergeIncomplete`` so the finalization job retries, and the donor branch
resumes them on every later attempt, regardless of mode, and never runs N's
own derived effects. The finalizer runs that resume before its fanout claim,
which fences the discarded donor; a failed refresh releases its own lease.

Races are settled by the survivor revision (``smart_merge.revision`` and
``refreshed_revision``): an absorb needs no refresh owed, so a refresh never
persists a transcript older than the latest absorb.

**`JEV_LANE`** = `'conversation_smart_merge'`

**`RECORD_VERSION`** = `1`

**`_FLATTEN_REASONS`** = `frozenset({'flatten_ancestor_invalid', 'flatten_ancestor_user_managed', 'flatten_ancestor_cap', 'flatten_content_changed`

**`_INCOMPLETE_CODES`** = `frozenset({'donor_receipt_revision_changed', 'refresh_lease_busy', 'survivor_changed_before_refresh', 'refresh_not_persi`

**`_DEFERRED_RETRACTION`** = `(DestructiveOperationInProgress, LegalHoldActive, LegalHoldAuthorityUnavailable)`


## class `SmartMergeIncomplete(RuntimeError)`

An absorb committed but its cleanup or survivor refresh did not finish; retry the job.

## class `_MergePlan` *(internal)*

### `__init__(self, survivor_id: str, expected_revision: int, record: dict[str, Any], gap: Optional[float], expected_survivor_sync_revision: Any = None, expected_donor_sync_revision: Any = None, same_recording: bool = False, last_fragment_id: Optional[str] = None, wallclock_gap: bool = False, admission_path: Optional[str] = None, donor_notes_present: bool | None = None)`

## Functions

### `async smart_merge_step(uid: str, conversation_id: str, initial_row: Mapping[str, Any], *, trigger: ProcessingTrigger, owner: str) -> bool`

Returns True when N is (now) a donor: the caller must skip N's own derived effects.

``initial_row`` is the finalizer's pre-processing read, used only for the
free donor check, so ``off`` stays I/O-free.

### `decide_and_apply(uid: str, conversation_id: str, *, mode: SmartMergeMode, trigger: ProcessingTrigger, owner: str, before_processing: bool = False, finalization_fence: tuple[str, int, int] | None = None, processing_owner: str | None = None, donor_digest: str | None = None) -> bool`

`@conversation_scope`

### `absorb_before_notes(uid: str, conversation_id: str, *, trigger: ProcessingTrigger, owner: str, finalization_fence: tuple[str, int, int] | None = None, donor_digest: str | None = None) -> str | None`

Absorb a kept raw row; never run a donor's notes, tasks or memories.

A stored redirect always wins over this caller's stale in-memory transcript.
An already enriched row is never newly admitted as a donor on this path.

### `finish_absorb(uid: str, donor_id: str, *, owner: str, resumed: bool = False) -> None`

Replayable completion of a committed absorb: donor cleanup, then survivor refresh.

Idempotent: the cleanup receipt and the survivor's ``refreshed_revision``
make a repeat after a completed run a read-only no-op. ``resumed`` marks a
finalization retry of the donor; its success is logged as ``resumed_ok``.

### `refresh_survivor(uid: str, survivor_id: str, *, owner: str, settled: bool = False, skip_processing: bool = False) -> None`

Regenerate the survivor once for its current revision, under a short lease.

## Internal functions

### `_segments(row: Mapping[str, Any]) -> list[Mapping[str, Any]]`

### `_skip(mode: SmartMergeMode, reason: str, uid: str, conversation_id: str, gap: Optional[float] = None) -> None`

### `_user_tz(uid: str) -> ZoneInfo`

### `_decision_record(*, mode: SmartMergeMode, decision: str, reason: str, p_same: Optional[float], candidate_id: str, check: PairCheck, stretch_count: int, state_hash: Optional[str]) -> dict[str, Any]`

Server-only audit record: numbers and ids, never text.

### `_ask(state: str) -> Optional[float]`

### `_pair_state(uid: str, new_row: Mapping[str, Any], new_segments: Sequence[Mapping[str, Any]], survivor: Mapping[str, Any], survivor_segments: Sequence[Mapping[str, Any]], rows: Sequence[Mapping[str, Any]], survivor_id: str, *, same_recording: bool, last_fragment_row: Optional[Mapping[str, Any]]) -> Optional[tuple[str, int]]`

The Jev question text and stretch count for this pair, or None when it
cannot be phrased.

With ``same_recording`` the two endpoints' drifted speech ``started_at`` is
replaced by their server ``created_at`` so the stated gap is the real
wall-clock gap; A's transcript is the newest fragment's own decoded row.
Every other field — question, stretch, ledger payload — stays unchanged.

### `_normalize_p_same(p_same: Any) -> Optional[float]`

### `_decide(uid: str, conversation_id: str, *, mode: SmartMergeMode, trigger: ProcessingTrigger, owner: str, before_processing: bool = False) -> Optional[_MergePlan]`

Ask (or reuse) the decision; a plan only in merge mode at or above the threshold.

### `_absorb(uid: str, conversation_id: str, plan: _MergePlan, *, mode: SmartMergeMode, owner: str) -> bool`

### `_incomplete_cause(error: Exception) -> str`

An exception class name or one of this module's fence codes; never message text.

### `_cleanup_donor(uid: str, donor_id: str, donor: Mapping[str, Any], survivor_id: str) -> None`

The sync bridge's receipt protocol, for one donor.

### `_cleanup_flattened_ancestors(uid: str, donor_id: str, donor: Mapping[str, Any], survivor_id: str) -> None`

The sync-bridge receipt protocol, for each ancestor a committed flatten absorbed.

Only a donor whose marker recorded a flatten owes the extra pass: legacy
donors keep the old single-source cleanup with no added reads. The work set
is the donor's own persisted ``sync_merged_from`` — bounded by the absorb
cap, never the survivor's later sources — and every listed source must
still be a tombstone pointing at the survivor; a missing or foreign row is
owed work (``flatten_cleanup_source_invalid``), never silently dropped. An
already-cleaned ancestor is a read-only no-op on replay.

### `_refresh_claimed(uid: str, survivor_id: str, claimed: int, *, owner: str, skip_processing: bool = False) -> None`

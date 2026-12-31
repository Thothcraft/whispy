# `utils.sync.assignment_errors`

<small>`utils/sync/assignment_errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/assignment_errors.py)</small>

Typed intake outcomes: user authority is terminal, corrupt lineage is loud.

**`SYNC_ASSIGNMENT_CONFLICT_SUBTYPES`** = `frozenset((reason.value for reason in SyncAssignmentConflictReason))`

**`SYNC_ASSIGNMENT_CONFLICT_STRUCTURAL`** = `frozenset({SyncAssignmentConflictReason.PROVENANCE_MISMATCH.value, SyncAssignmentConflictReason.REDIRECT_CYCLE.value, Sy`

**`SYNC_ASSIGNMENT_CONFLICT_AWAITING_WRITER`** = `frozenset({SyncAssignmentConflictReason.LIVE_TARGET_NOT_PERSISTED.value, SyncAssignmentConflictReason.LINEAGE_OWNERSHIP_`


## class `SyncAssignmentConflictReason(StrEnum)`

One bounded token per raise site; ``other`` is only the unlabeled fallback.

- **`OTHER`** = `'other'`
- **`PROVENANCE_MISMATCH`** = `'provenance_mismatch'`
- **`REDIRECT_CYCLE`** = `'redirect_cycle'`
- **`REDIRECT_CHAIN_TOO_LONG`** = `'redirect_chain_too_long'`
- **`DONOR_TOMBSTONE_NO_REDIRECT`** = `'donor_tombstone_no_redirect'`
- **`ANCESTRY_FLATTEN_REJECTED`** = `'ancestry_flatten_rejected'`
- **`SIZE_CAP_ROLLOVER_UNAVAILABLE`** = `'size_cap_rollover_unavailable'`
- **`CORRECTED_SPEECH_CHANGED`** = `'corrected_speech_changed'`
- **`BRIDGE_SOURCE_NOT_TOMBSTONE`** = `'bridge_source_not_tombstone'`
- **`CONTAINED_DONOR_NOT_CONTAINED`** = `'contained_donor_not_contained'`
- **`LIVE_TARGET_NOT_PERSISTED`** = `'live_target_not_persisted'`
- **`LINEAGE_OWNERSHIP_AMBIGUOUS`** = `'lineage_ownership_ambiguous'`
- **`RECORD_TARGET_MISSING`** = `'record_target_missing'`
- **`RECORD_TARGET_RETIRED`** = `'record_target_retired'`
- **`RECORD_TARGET_DISCARDED`** = `'record_target_discarded'`
- **`RECORD_FINALIZE_PENDING`** = `'record_finalize_pending'`
- **`RECORD_ROUTE_OWNER_CHANGED`** = `'record_route_owner_changed'`
- **`RECORD_PRIVACY_CHANGED`** = `'record_privacy_changed'`
- **`V3_CUSTODY`** = `'v3_custody'`

## class `SyncAssignmentSuperseded(RuntimeError)`

Deleted or user-managed lineage must not be recreated by WAL retries.

## class `SyncAssignmentConflict(RuntimeError)`

A provenance mismatch or corrupt redirect requires visible investigation.

### `__init__(self, message: str, *, subtype: str = SyncAssignmentConflictReason.OTHER) -> None`

## Functions

### `bounded_sync_assignment_subtype(subtype: object) -> str`

Return a low-cardinality assignment-conflict subtype for diagnostics.

### `sync_assignment_conflict_strikes(subtype: object, lane: str) -> bool`

Whether this conflict counts toward the bounded pause instead of retrying forever.

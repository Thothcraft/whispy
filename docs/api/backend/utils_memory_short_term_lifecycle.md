# `utils.memory.short_term_lifecycle`

<small>`utils/memory/short_term_lifecycle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/short_term_lifecycle.py)</small>

**`SHORT_TERM_LIFECYCLE_POLICY_VERSION`** = `'short_term_lifecycle.v1'`


## class `ShortTermLifecycleOutcome(str, Enum)`

- **`remain_short_term`** = `'remain_short_term'`
- **`promote_to_long_term`** = `'promote_to_long_term'`
- **`archive`** = `'archive'`
- **`reject_or_hide`** = `'reject_or_hide'`
- **`source_tombstoned`** = `'source_tombstoned'`

## class `ShortTermDisposition(str, Enum)`

- **`promote_to_long_term`** = `'promote_to_long_term'`
- **`archive`** = `'archive'`
- **`reject_or_hide`** = `'reject_or_hide'`

## class `ShortTermLifecycleDecision`

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `ShortTermLifecycleOutcome`
- **`default_access_allowed`** = `bool`
- **`requires_lifecycle_decision`** = `bool`
- **`audit_metadata`** = `Dict[str, Any]`

## Functions

### `evaluate_short_term_lifecycle(item: MemoryItem, *, now: Optional[datetime] = None, disposition: Optional[ShortTermDisposition | str] = None) -> ShortTermLifecycleDecision`

## Internal functions

### `_coerce_aware_utc(value: datetime) -> datetime`

### `_coerce_disposition(disposition: Optional[ShortTermDisposition | str]) -> Optional[ShortTermDisposition]`

### `_audit_metadata(item: MemoryItem, *, now: datetime, decision_reason: str, expiry_at: datetime, disposition: Optional[ShortTermDisposition]) -> Dict[str, Any]`

### `_decision(item: MemoryItem, *, now: datetime, expiry_at: datetime, outcome: ShortTermLifecycleOutcome, default_access_allowed: bool, requires_lifecycle_decision: bool, decision_reason: str, disposition: Optional[ShortTermDisposition] = None) -> ShortTermLifecycleDecision`

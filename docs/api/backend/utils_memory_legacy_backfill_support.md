# `utils.memory.legacy_backfill_support`

<small>`utils/memory/legacy_backfill_support.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/legacy_backfill_support.py)</small>

Small dependency-free contracts for explicit UID-scoped legacy repair.

LIFECYCLE: permanent

## class `LegacyBackfillInventoryReport`

Content-free legacy inventory for bounded repair planning.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`source_count`** = `int`
- **`bucket_counts`** = `Dict[str, int]`
- **`admitted_candidate_count`** = `int`
- **`content_character_count`** = `int`
- **`estimated_tokens`** = `int`
- **`admitted_candidate_estimated_tokens`** = `int`

## class `RefreshedApplyAttempt(Generic[ControlT, ResultT])`

Decorators: `dataclass(frozen=True)`

- **`control`** = `ControlT`
- **`result`** = `Optional[ResultT]`
- **`error`** = `Optional[Exception]`

## Functions

### `apply_with_control_refresh(*, control: ControlT, apply_fn: Callable[[ControlT], ResultT], refresh_control: Callable[[], ControlT], retry_once: bool) -> RefreshedApplyAttempt[ControlT, ResultT]`

Retry one deterministic row mutation after refreshing its control head.

### `fetch_active_legacy_rows(uid: str, *, db_client: Any, reader: Callable[..., List[Dict[str, Any]]], is_active: Callable[[Dict[str, Any]], bool], scan_page_size: int) -> List[Dict[str, Any]]`

Page a raw legacy reader before applying its in-process active filter.

### `rows_missing_canonical_destinations(rows: Sequence[Dict[str, Any]], *, has_destination: Callable[[Dict[str, Any]], bool]) -> List[Dict[str, Any]]`

Select source rows that still need idempotent canonical reconciliation.

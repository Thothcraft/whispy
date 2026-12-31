# `utils.memory.canonical_visibility_filter`

<small>`utils/memory/canonical_visibility_filter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_visibility_filter.py)</small>

Shared canonical default-visibility filter (WS-L / overnight finding B).

§1.3: processed + active + short_term memories remain default-visible even though the
L2 lifecycle filter withholds them until explicit disposition.

**`_L2_PROCESSED_REQUIRES_DISPOSITION`** = `'short_term_l2_processed_requires_explicit_lifecycle_disposition'`


## Functions

### `batch_canonical_expiry_observations() -> Iterator[None]`

`@contextmanager`

Collect per-row expiry observations and emit one warning for the batch.

Visibility is unchanged. The batch only collapses the read-path log that
the keyset walker used to emit once per singleton filter call.

### `filter_canonical_default_visible_items(items: List[MemoryItem], *, policy: MemoryAccessPolicy, now: datetime) -> List[MemoryItem]`

Return default-visible canonical items, including §1.3 processed short_term.

## Internal functions

### `_expired_active_pending_terminal_count(items: List[MemoryItem], *, now: datetime) -> int`

### `_emit_expiry_disposition_observation(count: int) -> None`

### `_log_expiry_disposition_observations(items: List[MemoryItem], *, now: datetime) -> None`

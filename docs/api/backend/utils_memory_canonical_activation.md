# `utils.memory.canonical_activation`

<small>`utils/memory/canonical_activation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_activation.py)</small>

Canonical memory activation gates shared by routes and background writers.

## class `CanonicalWriteDecision`

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`memory_system`** = `MemorySystem`
- **`fail_closed`** = `bool`
- **`reason`** = `str`

## Functions

### `canonical_write_decision(uid: str, *, db_client: Any) -> CanonicalWriteDecision`

Resolve universal write readiness without an entitlement ceremony.

The per-user apply ledger is lazily created on first write.  Existing state
is parsed strictly; malformed or cross-UID state fails closed and never
routes the submission to a historical writer.

### `canonical_write_enabled(uid: str, *, db_client: Any) -> bool`

Return true when universal canonical apply state is writable.

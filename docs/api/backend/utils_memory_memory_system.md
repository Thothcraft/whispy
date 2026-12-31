# `utils.memory.memory_system`

<small>`utils/memory/memory_system.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/memory_system.py)</small>

Universal memory-system identity and apply-state provisioning helpers.

The enum is retained as a compatibility type for older call sites, but product
authority is no longer selected by a UID cohort.  Every authenticated, nonblank
UID resolves to the canonical system.  Invalid identity input is rejected by
callers before a Firestore path is constructed; it is never treated as an
entitled or legacy account.

**`MEMORY_SYSTEM_FIELD`** = `'memory_system'`

**`CANONICAL_APPLY_READ_TIMEOUT_SECONDS`** = `float(os.getenv('CANONICAL_APPLY_READ_TIMEOUT_SECONDS', '3'))`

**`CANONICAL_MEMORY_MAINTENANCE_REGISTRY_COLLECTION`** = `'canonical_memory_maintenance_registry'`

**`CANONICAL_MEMORY_MAINTENANCE_CURSOR_PATH`** = `'canonical_memory_maintenance_control/cursor'`

**`CANONICAL_MEMORY_MAINTENANCE_REGISTRY_SCHEMA_VERSION`** = `1`


## class `CanonicalApplyStateUnavailable(RuntimeError)`

The canonical apply-control state cannot be safely read or provisioned.

## Functions

### `ensure_canonical_apply_control_state(uid: str, *, db_client: Any) -> MemoryControlState`

Read or atomically self-provision the canonical apply control state.

A missing state is the normal first-write path.  An existing malformed,
cross-UID, or unreadable state fails closed so a producer cannot create a
second ledger or fall back to historical writes.

### `canonical_memory_maintenance_registry_path(uid: str) -> str`

### `delete_canonical_memory_maintenance_registry_entry(uid: str, *, db_client: Any) -> None`

Delete the content-free inventory marker during account wipe.

## Internal functions

### `_ensure_maintenance_registry_entry(uid: str, *, db_client: Any) -> None`

Register a UID without storing content or entitlement metadata.

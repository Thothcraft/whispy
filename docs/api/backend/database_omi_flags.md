# `database.omi_flags`

<small>`database/omi_flags.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/omi_flags.py)</small>

Omi feature-flag store: a dedicated Firestore database, never the customer-data project.

Dev and prod share the customer Firestore, so flags live in their own project
(``OMI_FLAGS_FIRESTORE_PROJECT``, optional ``OMI_FLAGS_FIRESTORE_DATABASE``) where
only the flag writer can write. Unset project means the store is unconfigured and
every reader falls back to its previous source. Runtime docs:
``backend/docs/runbooks/omi-flags.md``.

Layout:
- ``omi_flags/{key}``: one runtime rule per flag (see ``utils.omi_flags.FlagRule``).
- ``omi_flags_meta/state``: ``{version}``, bumped by every write; readers poll it.
- ``omi_flags_audit/{auto}``: append-only change log written in the same transaction.

**`FLAGS_COLLECTION`** = `'omi_flags'`

**`META_COLLECTION`** = `'omi_flags_meta'`

**`META_DOC`** = `'state'`

**`AUDIT_COLLECTION`** = `'omi_flags_audit'`

**`REDIS_VERSION_KEY`** = `'omi_flags:version'`

**`READ_TIMEOUT_SECONDS`** = `3.0`

**`REDIS_TIMEOUT_SECONDS`** = `0.25`


## class `StaleRuleError(RuntimeError)`

The stored rule changed after the caller read it; nothing was written.

## Functions

### `store_target() -> tuple[str, str] | None`

(project, database) of the flag store, or None when unconfigured. Read at call time.

### `flags_client() -> Any | None`

### `read_version(client: Any) -> int`

### `read_all(client: Any) -> tuple[int, dict[str, dict[str, Any]]]`

Version first, then rules: a write racing the read is picked up by the next version poll.

### `read_redis_version() -> int | None`

Fast-path change signal. None on a miss or any Redis error (the Firestore poll still runs).

### `publish_redis_version(version: int) -> bool`

### `read_audit(client: Any, key: str, limit: int = 20) -> list[dict[str, Any]]`

### `write_rule(client: Any, key: str, rule: dict[str, Any] | None, *, actor: str, reason: str, expected: dict[str, Any] | None = _UNCHECKED) -> int`

Replace (or delete, when ``rule`` is None) one flag, bump the version and audit it atomically.

``expected`` is the rule the caller read (None when absent). When given, the write is refused with
StaleRuleError if the stored rule has since changed, so a decision made on that snapshot cannot
overwrite a concurrent write.

## Internal functions

### `_client_for(project: str, database: str) -> Any`

`@lru_cache(maxsize=4)`

### `_redis() -> Any`

`@lru_cache(maxsize=1)`

### `_rule_identity(rule: dict[str, Any] | None) -> tuple[bool, Any]`

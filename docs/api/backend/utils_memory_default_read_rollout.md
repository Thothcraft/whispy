# `utils.memory.default_read_rollout`

<small>`utils/memory/default_read_rollout.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/default_read_rollout.py)</small>

Universal default-memory authorization and global incident gate.

Released rollout-shaped response fields remain compatibility metadata; they do
not select users or storage authorities.

**`SUPPORTED_DEFAULT_READ_CONSUMERS`** = `{'mcp', 'developer_api', 'omi_chat'}`

**`DEFAULT_READ_ROLLOUT_SCHEMA_VERSION`** = `1`

**`DEFAULT_READ_ROLLOUT_TIMEOUT_SECONDS`** = `2.0`

**`GLOBAL_READ_GATE_PATH`** = `'memory_control/global_read_gate'`


## class `MemoryReadDecision(str, Enum)`

- **`USE_MEMORY`** = `'USE_MEMORY'`
- **`DENY_MEMORY`** = `'DENY_MEMORY'`

## class `GlobalReadGateDecision`

Decorators: `dataclass(frozen=True)`

- **`source_path`** = `str`
- **`read_decision`** = `MemoryReadDecision`
- **`reason`** = `str`

### `fallback_reason(self) -> Optional[str]`

`@property`

## class `DefaultReadRolloutDecision`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`source_path`** = `str`
- **`consumer`** = `str`
- **`rollout_capabilities`** = `MemoryRolloutCapabilities`
- **`app_has_default_memory_grant`** = `bool`
- **`archive_capability`** = `bool`
- **`vector_projection_commit_id`** = `Optional[str]`
- **`vector_repair_outbox_enabled`** = `bool`
- **`reason`** = `str`
- **`explicit_read_decision`** = `MemoryReadDecision | None`

### `read_decision(self) -> MemoryReadDecision`

`@property`

### `memory_default_enabled(self) -> bool`

`@property`

### `memory_default_mcp_enabled(self) -> bool`

`@property`

### `memory_default_developer_enabled(self) -> bool`

`@property`

### `memory_default_chat_enabled(self) -> bool`

`@property`

### `grant_reason_key(self) -> str`

`@property`

### `fallback_reason(self) -> Optional[str]`

`@property`

## Functions

### `normalize_global_read_gate(data: Any) -> GlobalReadGateDecision`

Normalize global memory read kill-switch state.

This gate is deliberately independent from per-user
`users/{uid}/memory_control/state`. Missing or malformed config denies memory
reads so product routes can fail before per-user Firestore/vector/item reads.

### `read_global_read_gate(*, db_client: Any) -> GlobalReadGateDecision`

Read the global emergency gate before optional consumer-grant state.

### `disabled_default_read_rollout_decision(*, uid: str, source_path: str, consumer: str, reason: str) -> DefaultReadRolloutDecision`

### `normalize_default_read_rollout_decision(*, uid: str, source_path: str, consumer: str, data: Any) -> DefaultReadRolloutDecision`

Normalize optional consumer grants without restoring per-UID rollout.

### `normalize_archive_read_rollout_decision(*, uid: str, source_path: str, consumer: str, data: Any) -> DefaultReadRolloutDecision`

Normalize persisted control state for explicit Archive product reads.

Archive access is intentionally stronger than default-memory reads: callers
need the usual memory default-read authorization plus a distinct server-owned
Archive capability in `users/{uid}/memory_control/state`. Client query flags
are not interpreted here and cannot grant Archive access.

### `read_default_read_rollout(*, uid: str, db_client: Any, consumer: str) -> DefaultReadRolloutDecision`

Read and normalize server-owned persisted default-read rollout state.

### `read_archive_read_rollout(*, uid: str, db_client: Any, consumer: str) -> DefaultReadRolloutDecision`

Read persisted default-read rollout plus server-owned Archive capability.

### `build_default_read_rollout_observability(decision: DefaultReadRolloutDecision) -> ObservabilityPayload`

## Internal functions

### `_payload_or_none(value: object) -> Payload | None`

### `_consumer_grants(data: dict[str, Any], consumer: str) -> tuple[bool, bool]`

Return universal defaults plus any explicit server-owned consumer grant.

Older accounts need no control-document backfill. An existing explicit grant
remains authoritative, including an explicit false opt-out. Malformed grant
structures fail closed instead of being treated as rollout state.

### `_get_firestore_document_snapshot(document_ref: Any) -> Any`

# `utils.memory.product_authorization`

<small>`utils/memory/product_authorization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/product_authorization.py)</small>

Canonical product authorization module (WS-G8a).

Neutral ``product_authorization`` is the source of truth. Canonical product authorization.

**`EXTERNAL_MEMORY_CONSUMERS`** = `{'third_party', 'developer_api', 'mcp'}`

**`MEMORY_OPERATION_REQUIRED_SCOPES`** = `{MemoryGrantOperation.DEFAULT_READ: 'memories.read', MemoryGrantOperation.ARCHIVE_READ: 'memories.archive.read', MemoryG`


## class `ProductAuthorizationContext`

Server-side context for memory product memory route authorization.

This is intentionally route-owned and fake-injectable. Request flags can
express intent (for example, explicit Archive search), but authorization is
derived from server-read rollout/control state and persisted capabilities.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`consumer`** = `str`
- **`surface`** = `str`
- **`app_id`** = `Optional[str]`
- **`key_id`** = `Optional[str]`
- **`scopes`** = `tuple[str, ...]`
- **`explicit_archive_request`** = `bool`
- **`requires_archive_capability`** = `bool`

## class `ProductAuthorizationDecision`

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`context`** = `ProductAuthorizationContext`
- **`db_client`** = `object`
- **`read_decision`** = `MemoryReadDecision`
- **`reason`** = `str`
- **`observability`** = `ObservabilityPayload`
- **`policy`** = `Optional[MemoryAccessPolicy]`
- **`global_gate`** = `Optional[GlobalReadGateDecision]`
- **`rollout`** = `Optional[DefaultReadRolloutDecision]`
- **`status_code`** = `int`

## class `MemoryGrantOperation(str, Enum)`

- **`DEFAULT_READ`** = `'default_read'`
- **`ARCHIVE_READ`** = `'archive_read'`
- **`WRITE`** = `'write'`

## class `AppKeyScopeGrantDecision`

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`context`** = `ProductAuthorizationContext`
- **`operation`** = `MemoryGrantOperation`
- **`reason`** = `str`
- **`required_scope`** = `str`
- **`observability`** = `ObservabilityPayload`
- **`policy`** = `Optional[MemoryAccessPolicy]`
- **`grant_path`** = `Optional[str]`
- **`status_code`** = `int`

## Functions

### `authorize_app_key_scope_memory_grant(context: ProductAuthorizationContext, *, persisted_grant_state: object, operation: MemoryGrantOperation) -> AppKeyScopeGrantDecision`

Authorize memory memory access for external app/key/scope consumers.

First-party Omi chat continues to be governed by the rollout/default-grant
path in `authorize_memory_product_memory_route`. External consumers must present
a server-authenticated app id, key id, verified scope, and matching persisted
app/key grant. Request-provided scopes alone never grant access.

### `authorize_memory_external_default_memory_read(context: ProductAuthorizationContext, *, db_client: object, read_app_key_grants_state: ReadAppKeyGrantsState = cast(ReadAppKeyGrantsState, getattr(app_key_grants_db, 'read_app_key_memory_grants_state'))) -> AppKeyScopeGrantDecision`

Compose authenticated external context with stored memory app/key grants.

This is the narrow route-ready seam for developer/MCP/third-party default
reads. It requires the caller to supply server-authenticated uid/app/key/scope
context, reads the server-owned grant document, and delegates to the shared
app/key/scope grant contract. Missing identity, missing scope, malformed
stored state, or missing grants fail closed; default-read policies never carry
Archive capability.

### `authorize_memory_external_default_memory_write(context: ProductAuthorizationContext, *, db_client: object, read_app_key_grants_state: ReadAppKeyGrantsState = cast(ReadAppKeyGrantsState, getattr(app_key_grants_db, 'read_app_key_memory_grants_state'))) -> AppKeyScopeGrantDecision`

Authorize an external memory write mutation (create/edit/delete).

Mirrors the read seam but delegates to the WRITE operation so the shared
app/key/scope grant contract enforces a persisted ``memories.write`` scope and
matching ``write`` capability flag. Legacy/read-only keys (``scopes=None`` or
no persisted ``write`` grant) fail closed, preventing mutations to canonical
memories before any external-memory service call.

### `authorize_memory_product_memory_route(context: ProductAuthorizationContext, *, db_client: object, read_global_gate: ReadGlobalGate = read_global_read_gate, read_default_rollout: ReadRollout = read_default_read_rollout, read_archive_rollout: ReadRollout = read_archive_read_rollout) -> ProductAuthorizationDecision`

Authorize a memory product memory route before any `memory_items` access.

The shared seam performs the server-side decision in one place:
global read gate/kill switch first, then optional persisted consumer-grant
state, and for Archive routes both explicit Archive intent and persisted
Archive capability. It never creates a default policy with Archive enabled.

## Internal functions

### `_app_context_payload(context: ProductAuthorizationContext) -> ObservabilityPayload`

### `_global_read_gate_observability(gate: GlobalReadGateDecision, context: ProductAuthorizationContext) -> ObservabilityPayload`

### `_rollout_observability(rollout: DefaultReadRolloutDecision, context: ProductAuthorizationContext) -> ObservabilityPayload`

### `_deny(*, context: ProductAuthorizationContext, db_client: object, read_decision: MemoryReadDecision, reason: str, observability: ObservabilityPayload, global_gate: GlobalReadGateDecision | None = None, rollout: DefaultReadRolloutDecision | None = None) -> ProductAuthorizationDecision`

### `_allow(*, context: ProductAuthorizationContext, db_client: object, global_gate: GlobalReadGateDecision, rollout: DefaultReadRolloutDecision, policy: MemoryAccessPolicy, observability: ObservabilityPayload) -> ProductAuthorizationDecision`

### `_grant_observability(context: ProductAuthorizationContext, operation: MemoryGrantOperation, required_scope: str, reason: str, grant_path: str | None = None) -> ObservabilityPayload`

### `_grant_decision(*, context: ProductAuthorizationContext, operation: MemoryGrantOperation, required_scope: str, reason: str, allowed: bool = False, policy: MemoryAccessPolicy | None = None, grant_path: str | None = None, status_code: int = 403) -> AppKeyScopeGrantDecision`

### `_lookup_app_key_grant(context: ProductAuthorizationContext, persisted_grant_state: object) -> tuple[GrantPayload | None, str | None, bool]`

### `_memory_consumer_for_context(context: ProductAuthorizationContext) -> MemoryConsumer`

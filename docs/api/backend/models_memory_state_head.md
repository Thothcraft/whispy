# `models.memory_state_head`

<small>`models/memory_state_head.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_state_head.py)</small>

Shared schema for the trusted canonical fields on ``memory_state/head``.

The state-head document also carries legacy-ledger metadata.  Writers must
therefore preserve these trusted fields rather than replacing the whole
document with only their own metadata.

**`MEMORY_STATE_HEAD_SCHEMA_VERSION`** = `1`

**`MEMORY_STATE_HEAD_SOURCE`** = `'memory_state_head'`


## Functions

### `trusted_memory_state_head_fields(*, uid: str, account_generation: Any, head_commit_id: Any, commit_sequence: Any) -> dict[str, Any] | None`

Return the trusted fields only when they satisfy the shared contract.

### `trusted_memory_state_head_fields_from_state(state: Mapping[str, Any], *, uid: str) -> dict[str, Any] | None`

Validate and extract trusted fields from a state-head document.

### `trusted_memory_state_head_fields_from_control(control: Mapping[str, Any], *, uid: str) -> dict[str, Any] | None`

Build trusted fields from the canonical apply-control record for repair.

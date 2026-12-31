# `database.desktop_beta_breakglass`

<small>`database/desktop_beta_breakglass.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/desktop_beta_breakglass.py)</small>

Atomic incident-only mutations for the hard-coded macOS Beta pointer.

**`BETA_BREAKGLASS_AUDITS_COLLECTION`** = `'desktop_beta_breakglass_audits'`

**`_INCIDENT_URL`** = `re.compile('^https://github\\.com/BasedHardware/omi/(?:issues|discussions)/[1-9][0-9]*(?:[/?#].*)?$')`

**`_REQUEST_ID`** = `re.compile('^https://github\\.com/BasedHardware/omi/actions/runs/[1-9][0-9]*/attempts/[1-9][0-9]*$')`


## Functions

### `rollback_beta(request: dict[str, Any], *, firestore_client: Any = None, now: datetime | None = None)`

### `emergency_rollout_beta(request: dict[str, Any], manifest: dict[str, Any], *, firestore_client: Any = None, now: datetime | None = None)`

## Internal functions

### `_required(value: object, field: str) -> str`

### `_request(request: dict[str, Any], operation: str) -> dict[str, Any]`

### `_manifest(snapshot: Any, message: str) -> dict[str, Any]`

### `_digest(manifest: dict[str, Any]) -> str`

### `_commit(transaction: Any, control_ref: Any, pointer_ref: Any, audit_ref: Any, target_ref: Any, request: dict[str, Any], operation: str, emergency_manifest: dict[str, Any] | None, now: datetime) -> dict[str, Any]`

`@transactional`

### `_execute(operation: str, request: dict[str, Any], *, emergency_manifest: dict[str, Any] | None = None, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

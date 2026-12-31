# `database.rollout_cohorts`

<small>`database/rollout_cohorts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/rollout_cohorts.py)</small>

Firestore transport for private cohorts; all clients remain lazy.

**`STT_CAP_DOCUMENT`** = `'stt-cap-dispatch'`

**`HELD_CONTENT_DOCUMENT`** = `'held-content'`

**`RAMP_DOC_ID`** = `'_ramp'`

**`RAMP_HISTORY_COLLECTION`** = `'history'`

**`RAMP_SCHEMA_VERSION`** = `1`

**`RAMP_NAMES`** = `('batch-pipeline', 'first-summary', 'batch-live-stt-retire', 'legacy-sync', 'batch-vendor-routing', 'new-owner-cell1')`

**`BATCH_NESTED_RAMP_NAMES`** = `('batch-live-stt-retire', 'batch-vendor-routing')`

**`LEGACY_SYNC_MODES`** = `('on', 'draining', 'dark')`

**`SERVING_READ_TIMEOUT_SECONDS`** = `1.0`

**`OPERATOR_READ_TIMEOUT_SECONDS`** = `10.0`

**`RAMP_ENVS`** = `('prod', 'staging', 'dev', 'local', 'offline')`

**`_CHANGE_KEYS`** = `frozenset({'percents', 'legacy_sync', 'locked_by'})`

**`_TOKEN_RE`** = `re.compile('[a-z][a-z0-9_]{0,39}')`

**`_ACTOR_RE`** = `re.compile('[A-Za-z0-9][A-Za-z0-9_.:@|-]{0,63}')`


## class `RampDocumentError(ValueError)`

The `_ramp` document or a proposed change violates the contract schema; content-free message.

## class `RampRevisionConflict(RuntimeError)`

CAS lost: the document revision is not the expected one.

### `__init__(self, expected: int, actual: int)`

## Functions

### `read_stt_cap_cohort(*, firestore_client: Any | None = None) -> dict | None`

One process-wide control document, separate from private member records.

None means absent. Existing malformed documents must not look absent.
Validation and environment fencing belong to the runtime cache.

### `read_held_content_cohort(*, firestore_client: Any | None = None) -> dict | None`

One process-wide control document. None means absent; malformed stays present.

### `read_memberships(uid: str, *, firestore_client: Any | None = None) -> dict[str, dict[str, bool]]`

### `read_cohort_members(name: str, *, firestore_client: Any | None = None) -> tuple[str, ...]`

### `normalize_ramp_env(raw: Any) -> dict[str, Any]`

Validate one `envs.<env>` object. Nesting violations are left to callers (reader clamps, writer refuses).

### `normalize_ramp_document(raw: Any) -> dict[str, Any]`

### `check_ramp_nesting(env_doc: dict[str, Any]) -> None`

Writer rule: a batch-nested name never exceeds batch-pipeline (E decision 2).

### `empty_ramp_env() -> dict[str, Any]`

### `apply_ramp_change(before: dict[str, Any], change: Mapping[str, Any]) -> dict[str, Any]`

Pure merge of an operator/controller change onto one env object; validates the result.

### `read_ramp(*, firestore_client: Any | None = None, timeout: float = SERVING_READ_TIMEOUT_SECONDS) -> dict[str, Any] | None`

Point read of the control document (SDK retries off). None when absent; raises on malformed.

### `read_ramp_history(revisions: Iterable[int], *, firestore_client: Any | None = None) -> list[dict[str, Any]]`

Point reads of `_ramp/history/{revision:010d}` rows (no query, no index); absent rows are skipped.

### `write_ramp(env: str, change: Mapping[str, Any], *, expected_revision: int, actor: str, reason: str, gate_verdict: Mapping[str, Any] | None = None, at: str, firestore_client: Any | None = None) -> tuple[int, dict[str, Any], dict[str, Any]]`

CAS on `revision`; the history row is created in the same transaction. Returns (revision, before, after).

## Internal functions

### `_read_memberships(uid: str, client: Any) -> dict[str, dict[str, bool]]`

### `_percent_value(value: Any) -> float`

### `_optional_str(value: Any, field: str, limit: int = 128) -> str | None`

### `_audit_reason_base(reason: object) -> str`

### `_is_mapping(value: object) -> bool`

### `_is_token(value: object, pattern: re.Pattern[str]) -> bool`

### `_is_revision(value: object) -> bool`

### `_ramp_ref(client: Any) -> Any`

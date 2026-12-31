# `database.memory_non_active_routes`

<small>`database/memory_non_active_routes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_non_active_routes.py)</small>

Canonical non-active memory route persistence (WS-G7).

## class `NonActiveRoute(str, Enum)`

- **`review`** = `'review'`
- **`archive`** = `'archive'`
- **`context_only`** = `'context_only'`
- **`reject`** = `'reject'`
- **`hidden`** = `'hidden'`
- **`skip`** = `'skip'`

## class `NonActiveRouteStoreConflict(Exception)`

## class `_NonActiveRouteOutcomeBase(BaseModel)` *(internal)*

- **`model_config`** = `ConfigDict(validate_assignment=True)`
- **`uid`** = `str`
- **`route`** = `NonActiveRoute`
- **`idempotency_key`** = `str`
- **`source_ids`** = `List[str]`
- **`reason`** = `str`
- **`run_id`** = `str`
- **`patch_id`** = `Optional[str]`
- **`audit_metadata`** = `Dict[str, Any]`
- **`created_at`** = `datetime`
- **`default_long_term_visible`** = `bool`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('uid', 'idempotency_key', 'reason', 'run_id')` `@classmethod`

### `validate_source_ids(cls, value: List[str]) -> List[str]`

`@field_validator('source_ids')` `@classmethod`

### `validate_timezone(cls, value: datetime) -> datetime`

`@field_validator('created_at')` `@classmethod`

## class `NonActiveRouteOutcome(_NonActiveRouteOutcomeBase)`

- **`outcome_id`** = `Optional[str]`
- **`payload_fingerprint`** = `Optional[str]`

## class `PersistedNonActiveRouteOutcome(_NonActiveRouteOutcomeBase)`

- **`outcome_id`** = `str`
- **`payload_fingerprint`** = `str`

## Functions

### `persist_non_active_route_outcome(outcome: NonActiveRouteOutcome, *, db_client = db) -> PersistedNonActiveRouteOutcome`

## Internal functions

### `_persist_non_active_route_outcome_transaction(transaction, db_client, outcome: NonActiveRouteOutcome) -> PersistedNonActiveRouteOutcome`

`@transactional`

### `_with_persistence_fields(outcome: NonActiveRouteOutcome) -> PersistedNonActiveRouteOutcome`

### `_stable_outcome_id(uid: str, idempotency_key: str) -> str`

### `_payload_fingerprint(data: Dict[str, Any]) -> str`

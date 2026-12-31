# `database.cells.adapters._base`

<small>`database/cells/adapters/_base.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/_base.py)</small>

Transaction-bound domain helpers. No simulator or Firestore SDK dependency.

**`EVENT_SEQUENCE_SQL`** = `"CASE WHEN jsonb_typeof(doc->'sequence')='number' AND doc->>'sequence' ~ '^-?[0-9]+([.][0-9]+)?$' THEN (doc->>'sequence'`

**`EVENT_SEQUENCE_TYPE_SQL`** = `"CASE jsonb_typeof(doc->'sequence') WHEN 'null' THEN 0 WHEN 'boolean' THEN 1 WHEN 'number' THEN 2 WHEN 'string' THEN 4 W`

**`EVENT_SEQUENCE_DESC_SQL`** = `f"""({EVENT_SEQUENCE_TYPE_SQL}) DESC, ({EVENT_SEQUENCE_SQL}) DESC NULLS LAST, (CASE WHEN jsonb_typeof(doc->'sequence') I`

**`ACCOUNT_GENERATION_SQL`** = `"coalesce(doc->'account_generation', '0'::jsonb)=to_jsonb(%s::bigint)"`

**`P`** = `ParamSpec('P')`

**`R`** = `TypeVar('R')`


## class `Repo`

- **`domain`** = `str`

### `__init__(self, store: Any)`

### `receipt_entry(self, mutation_id, operation, data)`

Return the digest and the saved receipt itself, so a saved None result stays a replay.

### `receipt(self, mutation_id, operation, data)`

### `save(self, mutation_id, digest, result)`

### `check(self, entity, entity_id, data, expected_revision)`

**Internal methods**

### `_lock_in_order(self, collection, ids)`

Read (and so row-lock) ids in flush's sorted address order.

Multi-row bodies otherwise lock in caller order while buffered raw
writes lock sorted, and two such transactions can deadlock.

## class `WorkflowRepo(Repo)`

- **`entity_type`** = `type[BaseModel]`
- **`generation_error`** = `type[Exception]`
- **`collection`** = `''`

### `purge(self, space_id: str) -> int`

`@atomic`

**Internal methods**

### `_entity(self, row: Any, *, entity_id: str | None = None) -> Any`

### `_rows(self)`

### `_read(self, entity_id)`

### `_write_task(self)`

### `_generation(self, expected = None)`

### `_idempotent(self, operation, key, request, body)`

## Functions

### `generation_matches(row: dict, expected: int) -> bool`

Python twin of ACCOUNT_GENERATION_SQL: missing is 0, only JSON numbers match.

### `event_payloads(model: type[BaseModel], rows)`

Match the Firestore presentation model's skip-malformed read boundary.

### `scalar_order(value)`

### `atomic(fn: Callable[P, R]) -> Callable[P, R]`

## Internal functions

### `_jsonb_text(value) -> str`

Render like PostgreSQL jsonb::text: object keys by (length, bytes).

# `utils.batch_pipeline.shadow_transaction`

<small>`utils/batch_pipeline/shadow_transaction.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/shadow_transaction.py)</small>

Read-only document capabilities plus discarded transaction plans.

The assignment planner gets no SDK client, writer, commit or raw reference.
Only the injected bounded reader can leave this object. Planned writes are
counted and discarded in memory, never forwarded to a customer data plane.

## class `ShadowBoundaryError(RuntimeError)`

## class `Snapshot`

### `__init__(self, reference, data)`

### `to_dict(self)`

## class `Reference`

### `__init__(self, transaction, path)`

### `id(self)`

`@property`

### `path(self)`

`@property`

### `document_path(self)`

`@property`

### `belongs_to(self, transaction)`

### `parent(self)`

`@property`

### `collection(self, name)`

### `get(self, transaction = None, *, field_paths = None, **kwargs)`

## class `Collection`

### `__init__(self, transaction, path)`

### `parent(self)`

`@property`

### `document(self, name)`

## class `ShadowTransaction`

- **`set`** = `_discard_write`
- **`create`** = `_discard_write`
- **`update`** = `_discard_write`

### `__init__(self, owner, reader, *, seconds = 2, max_reads = 16, clock = time.monotonic)`

### `user(self)`

### `read(self, path, fields = None)`

### `commit(self, *args, **kwargs)`

### `next_part(self)`

A fresh discarded write phase; cached reads remain the same snapshot.

### `delete(self, *args, **kwargs)`

### `close(self)`

**Internal methods**

### `_check(self, path)`

### `_discard_write(self, reference, payload, **kwargs)`

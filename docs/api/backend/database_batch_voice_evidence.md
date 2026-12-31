# `database.batch_voice_evidence`

<small>`database/batch_voice_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_voice_evidence.py)</small>

Direct unit receipt reads; references never substitute for privacy/binding checks.

## Functions

### `load_reference(store, uid, segment_id, conversation_id)`

The returned item is reconstructed from trusted admission, never client input.

### `publish(store, item, uri, conversation_id)`

Pin the registered immutable object and bind it to the persisted projection.

Completion shortens cleanup_after separately; publishing never refreshes it.

### `prepared_reference(store, item)`

## Internal functions

### `_ref(store, table, key)`

### `_bound(job, result, uid, conversation_id)`

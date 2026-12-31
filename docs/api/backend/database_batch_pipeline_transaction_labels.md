# `database.batch_pipeline_transaction_labels`

<small>`database/batch_pipeline_transaction_labels.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_transaction_labels.py)</small>

Bounded transaction labels shared by serving pulls and shadow metadata.

**`SHADOW_STORE_OPERATIONS`** = `frozenset({'finish', 'offer', 'reserve', 'ready', 'projection_input', 'take', 'paid', 'handoff', 'start_recovery', 'reco`


## Functions

### `current_operation() -> str`

### `shadow_operation(operation: str)`

`@contextmanager`

### `pull_operation(operation: str, shard: str)`

`@contextmanager`

# `database.jobstore.index_config`

<small>`database/jobstore/index_config.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/index_config.py)</small>

Explicit, per-query discovery-index selection; Firestore retains every durable mutation.

The index mode is selected separately from shadowing. Its default-on kill switch and the mirror write
switch both return discovery to Firestore, while retained-copy erasure keeps its independent target.

**`_OFF`** = `frozenset({'0', 'false', 'off', 'no'})`

**`_LOCK`** = `threading.Lock()`


## Functions

### `selected_queries() -> frozenset[str]`

### `reads_enabled() -> bool`

### `index_from_env(mirror: Any) -> Any`

Reuse one wrapper per mirror/query selection so constructing a store cannot reset its safety sweep.

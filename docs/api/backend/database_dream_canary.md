# `database.dream_canary`

<small>`database/dream_canary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dream_canary.py)</small>

Only the reserved synthetic account may receive canary records.

**`RECORD_ID`** = `'dream-canary-conversation'`


## Functions

### `ensure_synthetic_owner(uid, *, firestore_client = None)`

### `reset_failures(*, firestore_client = None)`

Operator skip is not a pass and must not keep the previous failure streak.

### `failure_count(*, firestore_client = None)`

### `record_result(passed, *, firestore_client = None)`

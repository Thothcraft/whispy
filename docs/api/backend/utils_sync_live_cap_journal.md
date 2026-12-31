# `utils.sync.live_cap_journal`

<small>`utils/sync/live_cap_journal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_journal.py)</small>

Emergency encrypted fragment custody in the existing staging/redrive queue.

GCS and Firestore are independent failure domains. A confirmed create hands off
custody even while GCS is unavailable. No TTL, local file, new query or index.
Only the existing fragment-claim sealer may retire the recovered source.

**`JOURNAL_RPC_SECONDS`** = `3.0`


## class `PendingFragment(Exception)`

### `__init__(self, row: dict) -> None`

## Functions

### `defer(uid: str, encoded: bytes, source: Publication, metadata: dict, seconds: float, *, standalone: bool = False) -> None`

### `restore(uid: str, identity: str, row: dict, append: Callable) -> None`

One bounded put per sweep; append atomically replaces the inline journal.

A crash or lost reply before append leaves the encrypted journal. A later
put uses the original immutable identity and verifies an existing object.
Concurrent sweepers converge through append and the existing claim ledger.

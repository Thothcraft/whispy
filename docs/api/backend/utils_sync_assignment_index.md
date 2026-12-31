# `utils.sync.assignment_index`

<small>`utils/sync/assignment_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/assignment_index.py)</small>

Non-evicting capture interval index. Metadata only; no transcript or ciphertext.

Day documents are read and written in the same transaction as conversations.
The recent document remains a migration hint and cross-version serialization fence.

## class `AssignmentIndex`

### `__init__(self, transaction: 'firestore_transaction.Transaction', user_ref: 'DocumentReference') -> None`

### `read(self, interval: dict) -> ValuesView[dict]`

### `write(self, result: dict, replaced: set[str]) -> None`

## Functions

### `days_for(row: dict, *, padding: bool = False) -> list[str]`

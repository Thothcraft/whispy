# `database.batch_account_authority`

<small>`database/batch_account_authority.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_account_authority.py)</small>

Atomic, replayable account-policy mutations on the customer Firestore plane.

**`ACCOUNT_OPERATION_RETENTION`** = `timedelta(days=90)`


## class `ErasedAccountMutationRefused(RuntimeError)`

A privacy writer cannot recreate a permanently erased account.

## class `AccountMutationResult`

Decorators: `dataclass(frozen=True)`

- **`epoch`** = `int`
- **`purge_generation`** = `int | None`
- **`applied`** = `bool`

## Functions

### `account_authority_writer_enabled() -> bool`

### `mutate_account_authority(transaction: Any, reference: Any, operation_id: str, data: dict | None, *, client: Any, preimage: Any = None, merge: bool | None = None, begin_purge: bool = False, validate: Callable[[Any, dict], None] | None = None) -> AccountMutationResult`

Write one account authority and its epoch in a single transaction.

The caller allocates the operation ID before opening a retryable transaction.
Receipts hold counters and an expiry, keyed by a hash of the source family
and operation ID. They handle delayed replay within the retention window.
The head survives older binaries replacing the parent privacy document.

### `write_account_authority(transaction, reference, data, *, operation_id: str, preimage = None, merge = None, client = None)`

Route an existing transaction after its other reads have completed.

### `merge_account_authority(client, reference, data, *, operation_id = None)`

Route a standalone merge, preserving the single write when switched off.

## Internal functions

### `_write_source(writer, reference, data, merge)`

Preserve the original SDK operation, including its existence precondition.

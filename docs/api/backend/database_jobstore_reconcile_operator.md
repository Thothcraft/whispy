# `database.jobstore.reconcile_operator`

<small>`database/jobstore/reconcile_operator.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/reconcile_operator.py)</small>

One bounded operator page with a private, target-bound durable checkpoint.

Run under a supervised hard process deadline, with retained-target IAM auth.
No new target, owner identity, retention interval or production cohort is
inferred. A copy-source pass remains available with all mirror kills off.

**`_MAX_CHECKPOINT_BYTES`** = `32768`

**`_MAX_CURSOR_BYTES`** = `16384`


## Functions

### `reconcile_main(argv: list[str]) -> int`

## Internal functions

### `_private_regular(descriptor: int) -> None`

### `_checkpoint_lock(path: Path)`

`@contextmanager`

### `_checkpoint_read(path: Path, scope: str) -> dict`

### `_checkpoint_write(path: Path, state: dict) -> None`

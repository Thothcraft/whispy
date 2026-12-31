# `database.action_item_fence`

<small>`database/action_item_fence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_fence.py)</small>

Explicit task commit tickets; callers fence the commit they own.

Tickets span retries and are released on every exit, including ambiguous
commits. Redis uncertainty is handled by action_item_versions' poison protocol.
No SDK methods are patched here.

## class `ActionItemCommitFence`

### `__init__(self, uid: str)`

### `before_commit(self) -> None`

### `after_commit(self, committed: bool) -> None`

## Functions

### `fenced_action_item_commit(uid: str) -> Iterator[None]`

`@contextmanager`

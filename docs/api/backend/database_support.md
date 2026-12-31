# `database.support`

<small>`database/support.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/support.py)</small>

Support allowlist, field-masked activity reads, and mandatory audit persistence.

## Functions

### `get_support_access(caller_uid: str) -> dict[str, Any] | None`

### `get_support_activity(target_uid: str) -> dict[str, Any]`

### `write_support_audit(actor_uid: str, action: Literal['lookup', 'trace'], target_uid: str, email: str, *, window_from: datetime | None = None, window_to: datetime | None = None) -> None`

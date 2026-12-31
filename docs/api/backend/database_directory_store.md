# `database.directory.store`

<small>`database/directory/store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/directory/store.py)</small>

Separate-database routing authority and cross-user indexes (no serving callers).

Transaction retry discipline adapted from jobstore/postgres_store.py. All times
are supplied by the caller. Pool construction and enrollment belong to B2.

**`T`** = `TypeVar('T')`


## class `Space`

Decorators: `dataclass(frozen=True)`

- **`space_id`** = `str`
- **`kind`** = `str`
- **`cell`** = `str`
- **`region`** = `str | None`
- **`epoch`** = `int`
- **`signup_platform`** = `str | None`
- **`signup_os`** = `str | None`
- **`signup_platform_at`** = `float | None`
- **`created_at`** = `float`
- **`updated_at`** = `float`
- **`ramp_bucket`** = `float | None`
- **`ramp_revision`** = `int | None`

## class `OwnerTombstone`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`wipe_epoch`** = `int`
- **`cell`** = `str | None`
- **`created_at`** = `float`

## class `OwnerTombstoned(RuntimeError)`

A wiped identity cannot enroll again, even from an admitted old request.

## class `Membership`

Decorators: `dataclass(frozen=True)`

- **`space_id`** = `str`
- **`uid`** = `str`
- **`role`** = `str`
- **`state`** = `str`
- **`created_at`** = `float`
- **`revoked_at`** = `float | None`

## class `TokenRow`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`device_key`** = `str`
- **`token`** = `str`
- **`time_zone`** = `str | None`
- **`created_at`** = `float`
- **`updated_at`** = `float`

## class `DirectoryStore`

### `__init__(self, pool: Pool)`

### `get_or_create_personal_space(self, uid: str, *, now: float, cell: str, ramp_bucket: float | None = None, ramp_revision: int | None = None, signup_platform: str | None = None, signup_os: str | None = None, signup_platform_at: float | None = None) -> Space`

### `enroll_cell(self, uid: str, enroll: Callable[[], None]) -> None`

Hold admission through cell enrollment so a missing head cannot race wipe.

### `tombstone_owner(self, uid: str, *, now: float) -> OwnerTombstone`

Retain the original route and wipe epoch across purge and retries.

### `get_space(self, space_id: str) -> Space | None`

### `set_routing(self, space_id: str, *, cell: str | None = None, region: str | None = None, bump_epoch: bool = False, now: float) -> Space`

### `add_member(self, space_id: str, uid: str, *, now: float, role: str = 'member') -> None`

### `revoke_member(self, space_id: str, uid: str, *, now: float) -> bool`

### `is_active_owner(self, space_id: str, uid: str) -> bool`

### `memberships_for_space(self, space_id: str, *, active_only: bool = True) -> list[Membership]`

### `memberships_for_uid(self, uid: str, *, active_only: bool = True) -> list[Membership]`

### `upsert_token(self, uid: str, device_key: str, token: str, *, now: float, time_zone: str | None = None) -> None`

### `remove_token(self, token: str) -> bool`

### `tokens_for_uid(self, uid: str) -> list[TokenRow]`

### `register_public_conversation(self, conversation_id: str, owner_space_id: str, *, visibility: str, recording: bool = False, now: float) -> None`

### `unregister_public_conversation(self, conversation_id: str) -> None`

### `public_conversation_owner(self, conversation_id: str) -> str | None`

### `purge_owner(self, uid: str, *, now: float) -> int`

Raise on any error; FK cascades and cross-space memberships commit atomically.

The caller tombstones admission and drains writers first. Owner tombstones
deliberately survive this content purge, preventing identity resurrection.

**Internal methods**

### `_run(self, body: Callable[[Any], T]) -> T`

### `_lock_owner(conn: Any, uid: str) -> None`

`@staticmethod`

### `_lock_live_owner(cls, conn: Any, uid: str) -> None`

`@classmethod`

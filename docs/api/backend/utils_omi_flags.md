# `utils.omi_flags`

<small>`utils/omi_flags.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/omi_flags.py)</small>

In-process evaluation of Omi-owned feature flags (the PostHog flag replacement).

Every process holds one snapshot of ``database.omi_flags`` and re-checks its
version at most every ``REDIS_CHECK_SECONDS`` (Redis fast path) and
``STORE_POLL_SECONDS`` (Firestore ``meta`` doc, always, so a writer without Redis
access still propagates). A failed refresh keeps the last good snapshot.

A key absent from the store is ``None`` to callers: they keep their previous
source (PostHog) or the registry fail value. That makes migration per flag:
writing a rule moves that key, deleting it moves it back.

Rollout bucketing is PostHog's (``sha1("{key}.{uid}")`` over 15 hex digits), so a
flag imported at the same percentage keeps the same users.

**`REDIS_CHECK_SECONDS`** = `15.0`

**`STORE_POLL_SECONDS`** = `60.0`

**`_LONG_SCALE`** = `float(1152921504606846975)`

**`CLIENT_SURFACES`** = `('macos', 'mobile', 'web-app', 'windows')`

**`EMPTY`** = `Snapshot()`


## class `FlagRule`

Decorators: `dataclass(frozen=True)`

- **`key`** = `str`
- **`active`** = `bool`
- **`rollout_percentage`** = `float`
- **`variant`** = `str | None`
- **`payload`** = `str | None`
- **`allow_uids`** = `frozenset[str]`
- **`deny_uids`** = `frozenset[str]`
- **`surfaces`** = `tuple[str, ...]`

### `from_doc(cls, key: str, doc: Mapping[str, Any]) -> 'FlagRule'`

`@classmethod`

## class `Resolved`

Decorators: `dataclass(frozen=True)`

- **`enabled`** = `bool`
- **`variant`** = `str | None`
- **`payload`** = `str | None`

## class `Snapshot`

Decorators: `dataclass(frozen=True)`

- **`version`** = `int | None`
- **`rules`** = `Mapping[str, FlagRule]`

### `loaded(self) -> bool`

`@property`

## class `_SnapshotCache` *(internal)*

### `__init__(self) -> None`

### `reset(self) -> None`

### `get(self) -> Snapshot`

**Internal methods**

### `_refresh(self, now: float) -> None`

## Functions

### `rollout_hash(key: str, uid: str) -> float`

### `evaluate(rule: FlagRule, uid: str) -> Resolved`

### `snapshot() -> Snapshot`

### `resolve(key: str, uid: str) -> Resolved | None`

The flag for ``uid``, or None when the store is unconfigured, unreadable, or has no rule for ``key``.

### `resolve_surface(uid: str, surface: str) -> tuple[int | None, dict[str, Resolved]]`

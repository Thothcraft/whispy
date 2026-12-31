# `database.person_aliases`

<small>`database/person_aliases.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/person_aliases.py)</small>

Stable person rename and bounded exact-alias retention.

## class `_PeopleScanMemo` *(internal)*

### `__init__(self, parent)`

### `clear(self, *, preserve_seen = False)`

## Functions

### `people_scan_attempt()`

`@contextmanager`

Explicitly bound raw People reuse to ONE sync task attempt.

The integrator must enter/exit this at the attempt boundary, including retries,
errors and cancellation. There is no implicit request, thread, TTL or UID cache.
Inherited executor contexts become inactive when this scope exits. A new attempt
MUST enter a new scope, even when its Python context was copied from another.
Nested attempts are isolated; invalidate parent snapshots when returning.

### `normalized_person_alias(value: Any) -> str | None`

### `update_person_name_transaction(transaction: Any, person_ref: Any, name: str, expected_chat_state: dict | None = None) -> bool`

`@transactional`

Rename one stable person while retaining bounded exact aliases.

### `rename_person_retaining_aliases(db_client: Any, uid: str, person_id: str, name: str, *, expected_chat_state: dict | None = None) -> bool`

Rename an owner-scoped person and map concurrent deletion to missing.

### `dismiss_person_transaction(transaction: Any, person_ref: Any) -> bool`

`@transactional`

Soft-dismiss one person while preserving its history and voice data.

### `dismiss_person_soft(db_client: Any, uid: str, person_id: str) -> bool`

Soft-dismiss an owner-scoped person and map concurrent deletion to missing.

### `list_people(db_client: Any, uid: str, *, include_dismissed: bool = False, limit: Optional[int] = None, memoize: bool = False, memo_site: str = 'other') -> list[dict[str, Any]]`

List people; only audited, read-only context callers may opt into reuse.

Audited sync context and name-miss fallback callers may reuse generation-
checked raw rows. Learning projections and entitlement/privacy authority
remain live. Other mutation-adjacent callers keep memoize=False (the
default), and complete/dismissed exports always read live. Each hit decodes
its own raw copy, preserving Firestore value types.

### `find_person_by_name(db_client: Any, uid: str, name: str) -> dict[str, Any] | None`

Find the first active owner-scoped person with this display name, ignoring case.

An exact match costs one indexed query. Firestore has no case-insensitive equality,
so only a miss scans the owner's people, comparing names the way renames dedupe aliases.

## Internal functions

### `_memo_bound(name: str, default: int) -> int`

### `_invalidate_people_scans(*, preserve_seen = False)`

### `_people_write()`

`@contextmanager`

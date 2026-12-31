# `utils.support.holds`

<small>`utils/support/holds.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/support/holds.py)</small>

``hold`` commands: place, release, inspect and list legal holds.

A hold blocks Omi's destructive paths for one account (account wipe, cascade
and single-conversation deletes, memory deletes, purges); it never blocks the
user's product access (P7 Decision 4). Placement and release go through
``database.legal_holds.place_legal_hold`` so they contend on the same gate as
deletion and record ticket, actor, agent and reason on the hold and its event
history.

**`HOLD_ISSUER`** = `'admin'`

**`DEFAULT_REVIEW_DAYS`** = `180`

**`MAX_REVIEW_DAYS`** = `730`

**`_EVENTS_SHOWN`** = `20`

**`_EVENTS_SCAN`** = `2000`

**`_TOMBSTONE_SCAN_LIMIT`** = `50000`

**`_TOMBSTONE_PAGE`** = `500`

**`_HOLD_SCAN_LIMIT`** = `2000`


## class `HoldCommandError(RuntimeError)`

## Functions

### `status(args: argparse.Namespace, ctx: ActionContext, record: ActionRecord) -> dict[str, Any]`

### `place(args: argparse.Namespace, ctx: ActionContext, record: ActionRecord) -> dict[str, Any]`

### `release(args: argparse.Namespace, ctx: ActionContext, record: ActionRecord) -> dict[str, Any]`

### `list_holds(args: argparse.Namespace, ctx: ActionContext, record: ActionRecord) -> dict[str, Any]`

### `register(groups: Any) -> None`

## Internal functions

### `_firestore_client() -> Any`

### `_now() -> datetime`

### `_review_by(value: str | None, now: datetime) -> datetime`

### `_document_dict(client: Any, path: str) -> dict[str, Any] | None`

### `_events(client: Any, uid: str) -> list[dict[str, Any]]`

### `_held_deferred_deletes(client: Any, uid: str) -> dict[str, Any]`

Conversations the user deleted while held: hidden and retained, erasure owed after release.

### `_state(client: Any, uid: str) -> dict[str, Any]`

### `_audit(ctx: ActionContext, review_by: datetime | None) -> dict[str, Any]`

### `_assert_fence(uid: str, client: Any, *, expect_active: bool) -> None`

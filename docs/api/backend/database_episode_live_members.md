# `database.episode_live_members`

<small>`database/episode_live_members.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episode_live_members.py)</small>

Fenced live admission and repair of post-gap live members. Metadata only.

## Functions

### `place(uid: str, cid: str, *, template: Mapping[str, Any], firestore_client: Any, admission: bool = False, pending_at: datetime | None = None, deadline_floor: datetime | None = None) -> dict[str, Any] | str | None`

Return None for legacy placement, or committed owner with a rehome receipt.

The member, current pointer, episode and timeline fence share a transaction.
A close/assignment winner makes the other callback retry from fresh state.
Only a still-capturing member beyond a silence boundary may change owners.

## Internal functions

### `_remove_member(transaction: Any, root: Any, owner: Mapping[str, Any], cid: str, start: datetime) -> dict[str, Any]`

Read retained clocks before any writes; never remove a recording document.

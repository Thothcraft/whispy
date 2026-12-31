# `utils.episodes.home_membership`

<small>`utils/episodes/home_membership.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/home_membership.py)</small>

Home list suppression requires an acknowledged replacement, never just a link.

The header names episode snapshots held by this particular client. Older clients,
first loads, filtered lists and unfetched older pages keep their member rows.
Suppression happens after paging; the raw page size remains the storage cursor.

**`HELD_EPISODES_HEADER`** = `'X-Omi-Home-Episode-Ids'`

**`PAGE_SIZE_HEADER`** = `'X-Omi-Conversation-Page-Size'`

**`SUPPRESSED_HEADER`** = `'X-Omi-Home-Suppressed-Ids'`


## Functions

### `acknowledged_members(held: str) -> set[tuple[str, str]]`

### `suppress_held_members(uid: str, rows: list[dict], held: str) -> list[dict]`

### `held_for(request) -> str`

### `live_suppression_for(uid: str, request) -> bool`

### `project_list(uid: str, rows: list[dict], request, response, *, filtered: bool) -> list[dict]`

Home-only suppression retains the original storage count for pagination.

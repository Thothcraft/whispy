# `utils.home_feed.projection`

<small>`utils/home_feed/projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/home_feed/projection.py)</small>

Write-time compact display construction; no database, providers or transcripts.

Keep this outside utils.conversations: it is also used by the episode writer.
Content is encrypted separately even for standard-protection conversations.

**`DISPLAY`** = `'home_display'`

**`VERSION`** = `'home_display_version'`

**`SORT`** = `'home_sort_at'`

**`DISPLAY_FIELDS`** = `frozenset({DISPLAY, VERSION, SORT, 'home_started_at', 'home_projection_schema', 'home_has_tasks'})`


## Functions

### `content(row: Mapping[str, Any], kind: str) -> dict[str, Any]`

### `seal_display(uid: str, value: Mapping[str, Any]) -> str`

### `reveal_display(uid: str, blob: Any) -> dict[str, Any] | None`

### `stamp(uid: str, row: Mapping[str, Any], kind: str) -> dict[str, Any]`

Only a full logical row can establish projection coverage.

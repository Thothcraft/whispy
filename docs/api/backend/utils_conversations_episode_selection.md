# `utils.conversations.episode_selection`

<small>`utils/conversations/episode_selection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/episode_selection.py)</small>

Deterministic evidence filter; no identities or events are invented.

**`_CALL`** = `re.compile('\\b(google meet|zoom meeting|teams meeting|call ended|left the call|waiting for|microphone|muted)\\b', re.I)`

**`_GENERIC`** = `{'meeting', 'project', 'people', 'screen', 'working', 'work', 'update', 'notes', 'conversation', 'discuss', 'today', 'to`


## Functions

### `after_capture(item: Any, finished_at: str | None) -> bool`

### `deterministic_episode_selection(items: Sequence[Any], *, finished_at: str | None = None) -> list[Any]`

Conservative independent links, not names/co-occurrence alone. Speech is intact.

## Internal functions

### `_datetime(value: str | None) -> datetime | None`

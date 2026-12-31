# `utils.conversations.legacy_empty_wire`

<small>`utils/conversations/legacy_empty_wire.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/legacy_empty_wire.py)</small>

Read-only compatibility for released clients that infer STT from empty titles.

**`TERMINAL_TITLE`** = `'No summary'`


## Functions

### `terminal_noise(row: Mapping[str, Any]) -> bool`

### `project(row: dict[str, Any], *, noise: bool) -> dict[str, Any]`

Keep authoritative noise metadata, but prevent the old empty-text fallback.

Do not invent a summary, transcript or lifecycle result. A terminal caption
is used only on affirmative noise, and never replaces a nonempty title.
Both list rows and episode metadata need it: old clients merge them by ID.

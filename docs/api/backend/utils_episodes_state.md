# `utils.episodes.state`

<small>`utils/episodes/state.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/state.py)</small>

The compact episode state: what the cheap per-moment update reads and returns.

Pure: no I/O. The state is a few hundred tokens (topic, running bullets,
people, open questions, provisional items). The incremental update never sees
an earlier transcript, only this state plus the newest moment's text, so the
cost of a moment does not grow with the episode.

**`ITEM_KINDS`** = `frozenset({'task', 'reminder'})`

**`_SPACE`** = `re.compile('\\s+')`

**`_PLACEHOLDER_HEADING`** = `re.compile('^\\s*(new|unknown)\\b.*\\bmoment\\b', re.I)`

**`_SENTENCE_END`** = `re.compile('[.!?。！？](?=\\s|$)')`


## class `IncrementalUpdate`

A validated model answer for one moment.

Decorators: `dataclass`

- **`title`** = `str`
- **`moment_heading`** = `str`
- **`bullets`** = `list[str]`
- **`people`** = `list[str]`
- **`open_questions`** = `list[str]`
- **`new_items`** = `list[dict[str, Any]]`
- **`edits`** = `dict[str, dict[str, Any]]`
- **`drop_ids`** = `set[str]`

## class `InvalidUpdate(ValueError)`

The model answer is not the JSON object the prompt asked for.

## Functions

### `is_placeholder_heading(heading: str) -> bool`

### `trim_text(text: str, limit: int) -> str`

Fit text to a limit without ending mid-word: a whole sentence if most of one fits, else whole words.

### `clean_text(value: Any, limit: int) -> str`

One line, trimmed, bounded. Non-strings become empty.

### `new_item_id() -> str`

### `parse_update(raw: str, *, known_item_ids: Sequence[str]) -> IncrementalUpdate`

Parse and bound the model's JSON. Unknown item ids are ignored, never invented.

### `provisional_items(episode: Mapping[str, Any]) -> list[dict[str, Any]]`

### `render_state(episode: Optional[Mapping[str, Any]]) -> str`

The compact state the model reads back. Volatile, so it goes after the fixed prefix.

### `apply_update(episode: Mapping[str, Any], update: IncrementalUpdate, *, conversation_id: str, segment_offset: Optional[float], now: datetime, content_word_units: int | None = None) -> dict[str, Any]`

Fold one moment's answer into the stored state. Returns only the changed fields.

## Internal functions

### `_clean_list(values: Any, *, limit: int, chars: int) -> list[str]`

### `_parse_due(value: Any) -> Optional[datetime]`

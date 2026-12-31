# `utils.sync.intake_content_shadow`

<small>`utils/sync/intake_content_shadow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/intake_content_shadow.py)</small>

Post-commit, fixed-cardinality measurement of plain-sync append contents.

**`FIELD`** = `'_sync_intake_content_shadow'`

**`SPEECH`** = `frozenset({'new_speech', 'repeat_only'})`

**`SPANS`** = `frozenset({'unchanged', 'growth', 'changed', 'unknown'})`

**`INTAKE_CONTENT`** = `Counter('omi_sync_intake_content_shadow_total', 'Committed plain-sync merges by surviving speech and recorded extent cha`


## Functions

### `capture(conversation: dict, plans: list[Any]) -> None`

Use the same final survivors as live append_stats, without new reads.

Mark only the returned result after payload encoding. Aborted attempts do
not emit or persist observations. Size rollover plans each count once.

### `emit(conversation: dict) -> None`

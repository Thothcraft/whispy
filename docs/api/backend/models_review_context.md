# `models.review_context`

<small>`models/review_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/review_context.py)</small>

Bounded, verbatim speech excerpts from owner-scoped Review source snapshots.

**`MAX_CONTEXT_CHARS`** = `400`

**`MAIN_SEGMENT_CHARS`** = `300`


## Functions

### `question_source(item, records)`

Persist only this question's record and known speaker names, not the entire pass.

### `build_context(item, source, *, load_conversation = None)`

### `enrich_spelling(item, source, *, load_conversation = None, overwrite = False)`

## Internal functions

### `_date(value)`

### `_utf16_offset(text)`

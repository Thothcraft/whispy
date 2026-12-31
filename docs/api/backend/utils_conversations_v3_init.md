# `utils.conversations.v3`

<small>`utils/conversations/v3/__init__.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/__init__.py)</small>

Recording-derived conversations; independent of the episode engine.

## class `Conflict(RuntimeError)`

Retryable v3 ownership and source-revision conflicts.

## Functions

### `preview_wakes(rows, recordings) -> dict[str, datetime]`

Keep one recording pending per preview so the existing sweep can recover its deadline.

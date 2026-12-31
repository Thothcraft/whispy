# `database.serving_query_reads`

<small>`database/serving_query_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/serving_query_reads.py)</small>

Shared Firestore read queries for serving endpoints.

## class `_S4PromptSnapshot` *(internal)*

Decorators: `dataclass`

- **`id`** = `str`
- **`data`** = `dict`

### `to_dict(self)`

## Functions

### `list_active_desktop_prompt_snapshots(*, firestore_client = None)`

### `list_desktop_release_snapshots(*, firestore_client = None)`

### `find_fair_use_case_snapshots(case_ref: str, *, firestore_client = None)`

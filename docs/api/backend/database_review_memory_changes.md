# `database.review_memory_changes`

<small>`database/review_memory_changes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_memory_changes.py)</small>

Canonical fact replacement journal; history is reversed by append/supersede.

The canonical apply owns its ledger, lineage, privacy and outboxes. A durable
intent is written before it; a stable provenance action makes interrupted
applications recoverable without ever writing legacy memory projections.

## class `MemoryEdit(BaseModel)`

- **`memory_id`** = `str`
- **`content`** = `str`
- **`duplicate_memory_id`** = `str | None`

## Functions

### `record_memory_change(uid: str, change: ReviewChange, edit: MemoryEdit, edit_key: str, *, expected_records: dict | None = None) -> ReviewChange`

### `set_memory_undone(uid: str, change_id: str, undone: bool, data: dict) -> ReviewChange`

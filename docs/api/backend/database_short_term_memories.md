# `database.short_term_memories`

<small>`database/short_term_memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/short_term_memories.py)</small>

Legacy shadow short_term collection helpers (data drain only).

The universal runtime uses memory_items; these helpers remain for historical shadow rows
on cascade conversation delete (tombstone_source) and review-queue resolve (mark_consolidated).

## Functions

### `mark_consolidated(uid: str, short_term_id: str, commit_id: Optional[str]) -> None`

### `tombstone_source(uid: str, source_id: str) -> List[str]`

## Internal functions

### `_is_payload(value: object) -> TypeGuard[Payload]`

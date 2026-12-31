# `database.mem_db`

<small>`database/mem_db.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mem_db.py)</small>

**`_MAX_PROACTIVE_NOTI_ENTRIES`** = `50000`


## Functions

### `set_proactive_noti_sent_at(uid: str, *, app_id: str, ts: int, ttl: int = 30) -> None`

### `get_proactive_noti_sent_at(uid: str, app_id: str) -> int | None`

## Internal functions

### `_prune_proactive_noti(now: float) -> None`

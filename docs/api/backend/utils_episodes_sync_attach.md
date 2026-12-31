# `utils.episodes.sync_attach`

<small>`utils/episodes/sync_attach.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/sync_attach.py)</small>

Sync attachment orchestration; database transactions remain authoritative.

**`SYNC_UPDATE`** = `'sync_update'`


## Functions

### `attach(uid: str, conversation_id: str, row: Mapping[str, Any], c: Any, *, absorbed_from = None, attach_once, attach_recorded, repoint_absorbed, repoint_donors, end_discarded, record_recovered) -> str`

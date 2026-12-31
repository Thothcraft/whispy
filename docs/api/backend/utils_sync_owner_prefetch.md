# `utils.sync.owner_prefetch`

<small>`utils/sync/owner_prefetch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/owner_prefetch.py)</small>

Pipeline future downloads behind the existing serial, epoch-fenced head.

**`MAX_PREPARE_SECONDS`** = `8`

**`MAX_PREPARE_FILES`** = `20`


## Functions

### `warm_owner(uid: str, job_id: str, epoch: int) -> None`

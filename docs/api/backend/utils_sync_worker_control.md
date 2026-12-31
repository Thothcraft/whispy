# `utils.sync.worker_control`

<small>`utils/sync/worker_control.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/worker_control.py)</small>

Sequencer-backed pull RPC leaves. No application startup or pipeline imports.

**`CANDIDATES_PER_POLL`** = `100`


## Functions

### `claim() -> dict | None`

### `heartbeat(uid: str, job_id: str, epoch: int, token: str) -> bool`

### `complete(uid: str, job_id: str, epoch: int, token: str) -> bool`

### `fail(uid: str, job_id: str, epoch: int, token: str) -> bool`

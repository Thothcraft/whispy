# `database.sync_cap_holds`

<small>`database/sync_cap_holds.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_cap_holds.py)</small>

Transfer fenced sync-ledger ownership to durable, recoverable audio holds.

A held upload is acknowledged, but is not proof of completed transcription.
Only settlement of every referenced hold can publish that proof.

**`PROTOCOL`** = `'stt_cap_hold_v1'`


## Functions

### `mark_content_held(uid: str, content_id: str, job_id: str, result: dict, hold_ids: list[str], *, run_token: str | None = None, run_epoch: int | None = None) -> bool`

### `recovery_status(uid: str, content_id: str, hold_id: str) -> str`

### `settle_hold(uid: str, content_id: str, hold_id: str, response: dict, pieces: int) -> bool`

Idempotently join one recovered hold; never overwrite another owner.

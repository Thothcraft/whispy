# `utils.sync.completed_status`

<small>`utils/sync/completed_status.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/completed_status.py)</small>

Read-only legacy job reconciliation against durable content receipts.

The requested job remains the client handle even when a redrive completed the
same content under a new handle. A valid cap hold (``stt_cap_hold_v1``/``held``)
is answered like its completion: the dark fence (contract h) ACKs held content
with the ledger's job id and writes no Redis job, so its poll must reach a
terminal answer after the job TTL (M1 review L10-2). Unknown/failed work is
never ACKed.

A completed receipt whose result names a conversation the user deleted is the
one privacy denial answered terminally: the content was already processed, and
the user's deletion is the final word on it. The answer is ``completed`` with
an empty result and ``reason_code='conversation_deleted'``, so the phone ACKs
its WAL instead of confirming a 404 and re-uploading the deleted audio. No
deleted (or surviving) conversation ID is ever echoed.

## Functions

### `get_completed_legacy_status(job_id: str, uid: str, job: dict[str, Any] | None) -> dict[str, Any] | None`

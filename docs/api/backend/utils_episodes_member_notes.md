# `utils.episodes.member_notes`

<small>`utils/episodes/member_notes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/member_notes.py)</small>

Default-on live-member notes gate; explicit recording detail is a narrow escalation.

Lifecycle: ops_kill; owner home-overlap; permanent env kill switch.

**`DETAIL_LEASE_SECONDS`** = `processing_hold.MAX_HOLD_SECONDS + processing_hold.QUIET_SECONDS`

**`LIVE_MEMBER_NOTES_MAX_DEFERRAL_SECONDS`** = `180`

**`EXPLICIT`** = `frozenset({ProcessingTrigger.FIRST_OPEN, ProcessingTrigger.USER_REPROCESS, ProcessingTrigger.CLIENT_FINALIZE, Processing`


## class `LiveMemberNotesDeferred(processing_hold.ProcessingDeferred)`

A live episode still owns these notes; this is a scheduling wait.

## Functions

### `waits(uid: str, row: dict, trigger = ProcessingTrigger.SYNC_UPDATE) -> bool`

### `before_notes(uid, conversation, trigger, *, finalization_fence = None)`

### `before_model(uid, conversation, trigger, *, finalization_fence = None)`

The timeout's extra paid attempt is fenced separately from worker retries.

### `open_recording(uid: str, row: dict) -> None`

## Internal functions

### `_unavailable(outcome: str, error: Exception) -> None`

### `_key(uid, cid)`

### `_aged_job(uid, row)`

### `_bounded_retry(row)`

### `_settle_idle_owner(uid, owner)`

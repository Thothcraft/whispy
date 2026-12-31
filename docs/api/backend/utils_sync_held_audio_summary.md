# `utils.sync.held_audio_summary`

<small>`utils/sync/held_audio_summary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/held_audio_summary.py)</small>

Held-audio totals for clients. The dispatch flag off reads nothing and adds no field.

**`LIST_LIMIT`** = `20`


## Functions

### `next_utc_month_start(now: datetime | None = None) -> int`

00:00 UTC on the 1st. The transcription minute counter and the ladder budget both roll here.

### `plan_reset_at(subscription: Any = None, now: datetime | None = None) -> int`

When this account's transcription limit next reopens, computed on the server.

Hourly usage is aggregated by UTC year and month, and the ladder budget uses
the same boundary. A legacy Plus Stripe ``current_period_end`` can fall on
any day, but that renewal does not reopen the minute counter, so promising
it would transcribe before the date. The client displays this instant and
does not compute a month boundary itself.

### `client_held_audio(uid: str, *, allowance: Any | None = None, rows: list[dict] | None = None, summary: dict | None = None, subscription: Any = None, now: datetime | None = None) -> HeldAudioSummary | None`

None when dispatch enforcement is off, or when nothing is held and live capture is still funded.

The allowance is the one the subscription endpoint already resolved. This
function does not call ``funded_allowance`` when that object is passed.
With the flag on and a positive summary count, the reads are the summary
document plus one ordered query of at most ``LIST_LIMIT`` holds.

### `attach_subscription_held_audio(response: Any, uid: str, allowance: Any, subscription: Any = None) -> None`

Attach the summary without starting recovery. No-op, and no field, when dispatch enforcement is off.

## Internal functions

### `_load_summary(uid: str) -> dict`

### `_load_rows(uid: str) -> list[dict]`

### `_recordings(rows: list[dict]) -> list[HeldAudioRecording]`

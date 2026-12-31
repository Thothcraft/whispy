# `utils.stt.live_reason`

<small>`utils/stt/live_reason.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_reason.py)</small>

One content-free reason vocabulary for live failovers and health evidence.

The vocabulary itself lives in ``utils.observability.reasons.LiveSttReason``; the
frozensets below are the unchanged legacy view of it.

**`LIVE_STT_REASONS`** = `reason_values(LiveSttReason)`

**`LIVE_STT_FAILURE_REASONS`** = `LIVE_STT_REASONS - {'text', 'no_text'}`

**`LOCAL_DELIVERY_SEND_QUEUE_FULL`** = `LiveSttReason.SEND_QUEUE_FULL.value`

**`LOCAL_DELIVERY_REPLAY_SEND_STALLED`** = `LiveSttReason.REPLAY_SEND_STALLED.value`

**`LOCAL_DELIVERY_EXPIRED`** = `LiveSttReason.DELIVERY_EXPIRED.value`

**`LOCAL_DELIVERY_DEATH_REASONS`** = `frozenset({LOCAL_DELIVERY_SEND_QUEUE_FULL, LOCAL_DELIVERY_REPLAY_SEND_STALLED, LOCAL_DELIVERY_EXPIRED})`


## Functions

### `normalize_live_stt_reason(*reasons: str | None, default: str = 'connection_lost') -> str`

Prefer the first known cause; never return or parse free-text diagnostics.

Callers pass socket-owned causes before observer symptoms. An unknown
serving-socket death is connection_lost (a provider failure); explicit
session/account causes retain their own censored token. Text/no-text use
their own outcome token. ``other`` is the fallback metric's bucket, not a
latchable cause: it may be passed through when a socket already holds it,
but a miss never degrades to it — that is how untyped Soniox leg deaths
became the largest ``reason=other`` family after the live-tail catch-up
train (P59, 2026-10-22).

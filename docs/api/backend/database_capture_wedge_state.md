# `database.capture_wedge_state`

<small>`database/capture_wedge_state.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/capture_wedge_state.py)</small>

Atomic operational state for the capture-wedge self-heal detector.

One document per uid in ``capture_wedge_state`` carrying only operational
fields: ``first_seen_day`` (the UTC day the uid was first counted in the
wedge cohort) and ``last_nudge_at`` (the nudge cooldown stamp). Both claims
are transaction-owned so overlapping job ticks cannot double-count the daily
cohort or double-send a push. No tokens, transcripts, or device data live here.

A crash after a successful nudge claim may drop the nudge entirely — the
deliberate at-most-once tradeoff, preferred over double-sending to a user's
lock screen.

**`CAPTURE_WEDGE_STATE_COLLECTION`** = `'capture_wedge_state'`

**`WEDGE_NUDGE_COOLDOWN`** = `timedelta(hours=24)`


## Functions

### `claim_wedge_first_seen(uid: str, day: str, *, now: datetime | None = None, firestore_client: Any = None) -> bool`

Claim this uid's first-seen slot for ``day``; ``True`` only for the winner.

### `claim_wedge_nudge_cooldown(uid: str, *, cooldown: timedelta = WEDGE_NUDGE_COOLDOWN, now: datetime | None = None, firestore_client: Any = None) -> bool`

Claim the 24h nudge cooldown; ``True`` means the caller may send now.

Claimed before the send so two racing ticks cannot both pass the check. If
the process dies between claim and send the nudge is simply missed — the
at-most-once tradeoff documented in the module docstring.

## Internal functions

### `_client(firestore_client: Any = None) -> Any`

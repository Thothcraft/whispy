# `utils.messaging.turn_context`

<small>`utils/messaging/turn_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/turn_context.py)</small>

Authoritative channel request clocks and observed reminder confirmations.

**`FUTURE_SKEW`** = `timedelta(minutes=5)`

**`OLDEST_REQUEST`** = `timedelta(days=1)`


## Functions

### `parse_provider_instant(value)`

### `bound_provider_clock(stamp, *, now = None)`

### `request_clock(runtime, tz)`

### `channel_evidence(runtime, tz)`

### `phone_reminder_confirmation(due, tz, state)`

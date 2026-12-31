# `utils.other.daily_recap`

<small>`utils/other/daily_recap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/daily_recap.py)</small>

V4 recap producer: completed local days, explicit states, revision-aware retry.

No additional model call in shadow. The scheduler reuses the existing indexed
recipient queries, including their partial-read and retry contracts.

**`FLAG`** = `'CALLS_RECAP_MODE'`

**`GRACE`** = `timedelta(hours=1)`

**`DUE_HOUR`** = `1`


## Functions

### `completed_day(tz_name, at = None)`

### `scheduled_date(uid, tz_name, at, legacy_date)`

### `async select_recipients(timezones, target_hour, legacy_selector)`

### `generate(uid, date_str, start_date_utc, end_date_utc, *, legacy, prepare_delivery = None, user_initiated = False)`

### `delivery_allowed(uid, payload)`

A durable pending/failed stub is never proof that the model finished.

### `finish_legacy_stub(existing, payload)`

A mode rollback still completes already-admitted status rows in place.

## Internal functions

### `_persist(n, uid, date, existing, payload)`

### `_state(n, uid, date, existing, status, fingerprint = None)`

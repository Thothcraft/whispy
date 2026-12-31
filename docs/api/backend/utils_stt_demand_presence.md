# `utils.stt.demand_presence`

<small>`utils/stt/demand_presence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/demand_presence.py)</small>

Shared authenticated listen presence. Unknown, stale or mixed sessions require vendors.

Redis TIME owns leases. Stale members remain visible until explicit close or a
24-hour idle-key expiry: a failed heartbeat must never look like hidden demand.
No audio, transcript, credentials or user identifiers enter metric labels.

**`PRESENCE`** = `"\nlocal key = KEYS[1]\nlocal id = ARGV[1]\nlocal now = tonumber(redis.call('TIME')[1])\nif ARGV[2] == 'close' then\n  r`

**`_LOG_INTERVAL_SECONDS`** = `5.0`


## class `PresenceSnapshot(NamedTuple)`

- **`visible`** = `bool`
- **`unavailable`** = `bool`
- **`error`** = `str`

## Functions

### `error_class(exc: BaseException) -> str`

Closed set of failure classes; never exception text, which may carry host or key data.

### `async update_presence(uid: str, socket_id: str, state: str) -> PresenceSnapshot`

Visible requires a vendor; dependency failures retain visible admission.

## Internal functions

### `_log_unavailable(kind: str) -> None`

One bounded line per process per interval, so an outage cannot flood logs.

### `_key(uid: str) -> str`

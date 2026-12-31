# `sync_health_watchdog.dart`

<small>`services/sync_health_watchdog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sync_health_watchdog.dart)</small>

## enum `SyncHealthStatus`

## class `SyncHealthEvaluation`

## class `SyncHealthWatchdog`

Watches the paired pendant's sync pipeline to prevent silent multi-day
recording loss (#15501).

"Sync activity" is any proof that recordings are moving: BLE audio bytes
arriving from the pendant, a batch recording finalized on the phone, a WAL
accepted by the server, or the pendant (re)connecting. While any of those
flow, audio is either already safe on the phone or on the server, so the
upload drains (oldest-first, Retry-After, quiet refusals) own recovery.
Only a long silence across every signal is a stall the user must hear
about, because that is when a worn pendant's audio stops arriving with no
in-app surface to say so.

The threshold is a full day, not hours: the wedge monitor already surfaces
acute link stalls (minutes) and slow-burn upload stalls (2h with a backlog)
in-app; this alert is the out-of-app last resort. Anything shorter would
fire for the longest normal daily gap — a pendant charging overnight — and
a disconnect push is ruled out entirely (#3328). A day of total silence is
also far inside the multi-day losses users reported before noticing.

### `stopWatchdog()`

### `_publish(SyncHealthEvaluation evaluation)`

### `resetForTesting()`

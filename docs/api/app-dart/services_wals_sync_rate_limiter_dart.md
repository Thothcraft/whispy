# `sync_rate_limiter.dart`

<small>`services/wals/sync_rate_limiter.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_rate_limiter.dart)</small>

## enum `RateLimitReason`

Why uploads are currently paused.
- [fairUse]     : server explicitly returned a fair-use 429. Persisted —
mirrors server-side enforcement that survives client
restarts (the server keeps a 30-day restrict window).
- [backendBusy] : server marked a job `failed` with the stale-guard error
("Job timed out (background worker likely died)") — i.e.
the job sat queued because the backend pipeline is
saturated and never picked it up. In-memory only — once
the app restarts, the cooldown clears so the user sees
fresh state if the server has since recovered.
- [dispatchHold]: a per-account maintenance fence asked this account to
wait. Not a capacity problem: uploads resume on their own
when the fence lifts, so its copy must not say the
servers are busy.

## class `SyncRateLimiter extends ChangeNotifier`

Account-global cooldown for rate limiting (HTTP 429) on sync uploads.

When the server rate-limits uploads, the app must stop firing requests
until the window passes — otherwise it hammers the endpoint every minute,
amplifies the 429 storm, and burns each recording's retry budget so a
throttle is mislabelled as "couldn't process".

`fairUse` cooldowns are persisted (a relaunch during the window
shouldn't immediately resume hammering). `backendBusy` cooldowns are
in-memory only — they reflect transient server pressure and should not
survive an app restart that the user just did to "try again".

### `clockForTesting(DateTime Function()? clock)`

### `clear()`

Clear the cooldown after any successful upload.

### `clearRateLimit()`

Clear only the persisted fair-use rate-limit cooldown (HTTP 429),
preserving any active in-memory backend-busy cooldown. Used when a
fair-use status refresh confirms the restriction was lifted but the
backend may still be saturated and should keep its own backoff.

### `_scheduleExpiryNotification()`

# `sync_rate_limit_reconciliation.dart`

<small>`services/wals/sync_rate_limit_reconciliation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_rate_limit_reconciliation.dart)</small>

## Functions

### `shouldClearSyncRateLimitForFairUseStatus(Map<String, dynamic>? status)`

### `reconcileSyncRateLimitWithFairUseStatus(Map<String, dynamic>? status)`

Reconcile the persisted fair-use rate-limit cooldown against the latest
server-reported fair-use status. When the server reports a known non-hard
stage (`none`, `warning`, or `throttle`), the restriction has been lifted,
so we clear the persisted HTTP-429 backoff — but only the persisted state,
not an active backend-busy cooldown (see [SyncRateLimiter.clearRateLimit]).

Note: a paid subscription alone is NOT sufficient to clear the cooldown.
The backend preserves abuse-derived restrict/throttle states even for
paid users (`backend/utils/fair_use.py`), so we rely on the fair-use
status endpoint as the authoritative signal.

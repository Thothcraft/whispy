# `utils.stt.parakeet_request_metrics`

<small>`utils/stt/parakeet_request_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/parakeet_request_metrics.py)</small>

Parakeet GPU request time by caller.

The Parakeet pool serves live app uploads, sync (fresh and backfill), batch
recovery, shadow scoring and voice messages through the same `/v1` and `/v2`
transcribe routes, so server-side latency cannot say how much pool time each
caller buys. Each backend caller times its own outbound request here; the sum
of `omi_parakeet_request_seconds` per caller is the request time that caller
holds on the pool. Metrics only: nothing here changes a request.

The caller is explicit (`parakeet_caller(...)`) or, inside a sync attempt,
derived from that attempt's lane. Anything else is `other`.

**`CALLERS`** = `('app_proxy', 'sync_fresh', 'sync_backfill', 'sync_unknown', 'batch_recovery', 'shadow', 'voice_message', 'other')`

**`ROUTES`** = `('v1', 'v2')`

**`PARAKEET_REQUEST_SECONDS`** = `Histogram('omi_parakeet_request_seconds', 'Wall time of one backend HTTP request to Parakeet transcribe, by caller and r`

**`_SYNC_LANE_CALLERS`** = `{'fresh': 'sync_fresh', 'backfill': 'sync_backfill'}`


## Functions

### `parakeet_caller(name: str) -> Iterator[None]`

`@contextmanager`

Attribute Parakeet requests made in this context to `name`.

### `current_parakeet_caller() -> str`

### `observe_parakeet_request(route: str, caller: str | None = None) -> Iterator[None]`

`@contextmanager`

Time one outbound Parakeet request, success or failure.

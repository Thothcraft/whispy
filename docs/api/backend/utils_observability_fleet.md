# `utils.observability.fleet`

<small>`utils/observability/fleet.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/fleet.py)</small>

Bounded fleet counters and cumulative histogram deltas (no invented sums).

**`EVENTS`** = `Counter('omi_client_events_total', 'Client aggregated event deltas.', ['event', 'outcome', 'platform', 'build_channel'])`

**`REJECTED`** = `Counter('omi_client_telemetry_rejected_total', 'Rejected fleet beacon requests.', ['reason'])`

**`UPLOADS`** = `Counter('omi_sync_upload_total', 'Server-observed upload attempts: 202 is accepted, not completed.', ['outcome', 'platfo`

**`HISTOGRAMS`** = `FleetHistograms()`


## class `FleetHistograms(Collector)`

### `__init__(self) -> None`

### `describe(self) -> Iterable[Metric]`

### `add(self, name: str, platform: str, channel: str, buckets: list[dict[str, Any]]) -> None`

### `collect(self) -> Iterable[Metric]`

## Functions

### `reject(reason)`

### `record_summary(payload)`

### `record_upload(outcome, platform, channel)`

# `utils.observability.demand_cohort`

<small>`utils/observability/demand_cohort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/demand_cohort.py)</small>

Listen intent-to-treat telemetry. Only closed labels; pinned before provider selection.

**`DEMAND_COHORTS`** = `('admitted', 'eligible_control', 'ineligible')`

**`TRANSPORT_ORIGINS`** = `('initial', 'idle_reopened', 'replacement')`

**`WIRE_AUDIO`** = `Counter('omi_stt_provider_wire_audio_seconds_total', 'Listen PCM seconds successfully written to paid transports, includ`

**`SONIOX_CONNECTED`** = `Counter('omi_soniox_connected_seconds_total', 'Wall seconds a Soniox real-time websocket was open (the vendor bills this`

**`BATCH_WIRE_AUDIO`** = `Counter('omi_batch_live_stt_provider_wire_audio_seconds_total', 'Successful paid transport PCM seconds including replay,`

**`BATCH_CAPTURE_AUDIO`** = `Counter('omi_batch_live_stt_capture_audio_seconds_total', 'Decoded capture seconds before VAD/replay, pinned to batch pr`

**`CAPTURE_AUDIO`** = `Counter('omi_listen_demand_capture_audio_seconds_total', 'Decoded listen capture seconds before VAD or replay', ['demand`

**`INELIGIBLE_REASONS`** = `('recovery_off', 'unmanaged_chain', 'onboarding', 'phone_call', 'language_unqualified', 'no_profile')`

**`EXHAUSTED_SESSIONS`** = `Counter('omi_listen_demand_exhausted_sessions_total', 'Completed backend-STT sessions with or without an exhausted selec`

**`FAILURE_DETAIL`** = `Counter('omi_listen_demand_failure_detail_total', 'Listen fallback hops by bounded ramp-watch reason and capacity detail`

**`OUTPUT_EVENTS`** = `Counter('omi_listen_demand_output_events_total', 'Output waits started, delivered, or ended without output; unfinished w`

**`OUTPUT_LATENCY`** = `Histogram('omi_listen_demand_output_seconds', 'Time to delivered text from first decoded audio or a hidden-to-visible re`


## class `DemandTelemetry`

### `__init__(self, cohort: str, ineligible_reason: str | None = None)`

### `capture(self, seconds: float) -> None`

### `observe_visibility(self, payload) -> None`

### `delivered(self) -> None`

### `output_event(self, trigger: str, outcome: str) -> None`

### `finish(self) -> None`

## class `WireAudioMeter`

Pin at transport creation; call only after a successful binary audio write.

### `__init__(self, provider: str, sample_rate: int, channels: int = 1)`

### `written(self, data: bytes | str) -> None`

## class `ConnectedSecondsMeter`

Billed stream time for one paid transport, flushed incrementally so rates stay smooth.

Pin at transport creation; ``flush`` from the writer's wake-ups and once with
``close=True`` when the websocket ends. Seconds are counted exactly once.

- **`FLUSH_SECONDS`** = `5.0`

### `__init__(self, metric = None)`

### `flush(self, *, close: bool = False) -> None`

## class `MeteredSyncTransport`

Observe the Deepgram SDK's synchronous websocket write, below its error handling.

### `__init__(self, transport, meter: WireAudioMeter)`

### `__getattr__(self, name)`

### `send(self, data, *args, **kwargs)`

## Functions

### `transport_origin() -> str`

### `record_metric(metric, labels: dict, value: float = 1, *, observe: bool = False) -> None`

Metric lookup, label binding and mutation are outside the serving failure domain.

### `telemetry_call(owner, attribute: str, method: str, *args, **kwargs) -> None`

An absent or broken optional attachment must never interrupt the caller.

### `cohort_label(telemetry) -> str`

### `host_telemetry(host)`

### `host_cohort(host) -> str`

### `initialize_metric(metric, **labels) -> None`

### `current_telemetry()`

### `demand_cohort() -> str`

### `create_connected_meter()`

### `create_wire_meter(provider: str, sample_rate: int, channels: int = 1)`

### `attach_demand_telemetry(host, cohort: str, ineligible_reason: str | None = None)`

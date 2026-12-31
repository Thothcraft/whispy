# `utils.observability.listen_loop`

<small>`utils/observability/listen_loop.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/listen_loop.py)</small>

Listen event-loop health: loop lag, per-frame processing time and VAD inference rate.

These are the signals the listen HPA retune (D0b: CPU 55%, more sockets per pod) is watched on.
Labels are closed vocabularies only; never uid, session or conversation identifiers.

Kill switch: ``LISTEN_LOOP_METRICS_ENABLED`` (default on; ``false``/``0``/``off``/``no``
disables). It is read at the call boundary: once per probe start, once per session for
frame timing and once per VAD gate for window counting, so a rollback needs only an env
change and pod restart.

**`ENABLED_ENV`** = `'LISTEN_LOOP_METRICS_ENABLED'`

**`_OFF_VALUES`** = `frozenset({'false', '0', 'off', 'no'})`

**`LOOP_LAG_PROBE_INTERVAL_SECONDS`** = `0.25`

**`FRAME_CODECS`** = `('opus', 'aac', 'lc3', 'pcm8', 'pcm16', 'multi_channel', 'other')`

**`LISTEN_EVENT_LOOP_LAG_SECONDS`** = `Histogram('omi_listen_event_loop_lag_seconds', 'Event-loop scheduling lag measured as asyncio.sleep drift beyond the pro`

**`LISTEN_FRAME_PROCESSING_SECONDS`** = `Histogram('omi_listen_frame_processing_seconds', 'Wall time from receiving one client audio frame to being ready for the`

**`VAD_WINDOWS_TOTAL`** = `Counter('omi_vad_windows_total', 'Silero VAD windows inferred by the streaming VAD gate; rate() gives VAD inferences per`

**`VAD_INFERENCE_SECONDS_TOTAL`** = `Counter('omi_vad_inference_seconds_total', 'Wall seconds spent inside streaming VAD gate inference (conversion, bufferin`


## class `FrameTimer`

Times one audio frame at a time for a single listen session. No-op when disabled.

### `__init__(self, codec: Optional[str], *, multi_channel: bool = False, enabled: Optional[bool] = None)`

### `start(self) -> None`

### `stop(self) -> None`

## Functions

### `listen_loop_metrics_enabled() -> bool`

### `frame_codec_label(codec: Optional[str], *, multi_channel: bool = False) -> str`

### `record_vad_windows(windows: int, seconds: float) -> None`

### `ensure_loop_lag_probe(interval: float = LOOP_LAG_PROBE_INTERVAL_SECONDS) -> Optional[asyncio.Task]`

Start one lag probe per running loop; idempotent and safe to call on every session.

## Internal functions

### `async _probe_loop_lag(interval: float) -> None`

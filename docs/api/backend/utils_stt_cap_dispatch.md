# `utils.stt_cap_dispatch`

<small>`utils/stt_cap_dispatch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt_cap_dispatch.py)</small>

Funded-provider admission; legacy root counters exclude only receiver-held live audio.

**`_UNRESOLVED`** = `object()`

**`HELD_SPAN_MERGE_GAP_SECONDS`** = `0.5`

**`MAX_HELD_SPANS`** = `256`


## class `CapAllowanceDenied(Exception)`

A spend refusal, handled as durable audio custody rather than STT failure.

## class `LiveAdmission`

One balance shared by every channel, replay and replacement in a session.

Accepted packets debit a finite seconds or unit snapshot locally. Ladder
snapshots read open buckets near cap, and rescan on invalidation or at 900 seconds;
legacy admission keeps main's flush cadence. Provider queues may drain.

### `__init__(self, uid, source = None)`

### `refresh_due(self)`

### `async refresh(self, *, force = True, subscription = _UNRESOLVED)`

### `funded_paused(self) -> bool`

`@property`

### `allowed(self, provider)`

### `packet_allowed(self, data, provider, rate)`

### `note_held(self, received_at, seconds)`

Record the receipt span of audio the receiver denied before any provider.

Spans are wall clock, so channels overlap and bursts collapse to their
arrival time. Socket-level suppression of already-admitted queued audio is
not recorded: its receipt window may already be billed.

### `held_seconds_between(self, start, end)`

Held wall-clock seconds in [start, end]; spans ending by `end` are released.

### `record_suppressed(self, provider, seconds)`

### `send(self, raw, data, provider, rate, *args, **kwargs)`

### `observe_capture(self, admitted)`

## class `CapSocket(STTSocket)`

Keep receiving at cap, without opening a paid provider or ending capture.

### `__init__(self, admission, provider, rate, factory, raw = None)`

### `async resume(self)`

### `on_open(self, callback)`

### `set_wire_ledger(self, ledger)`

### `set_capture_axis_ledger(self, ledger)`

### `__class__(self) -> type`

`@property`

### `__class__(self, value: type) -> None`

`@__class__.setter`

### `__getattr__(self, name)`

### `is_connection_dead(self)`

`@property`

### `death_reason(self)`

`@property`

### `set_cap_capture(self, data, spans)`

### `suppress(self, data, start_sample = None)`

### `send(self, data, *args, **kwargs)`

### `finish(self)`

### `finalize(self, *args, **kwargs)`

## Functions

### `customer_funded(provider)`

### `funded_allowance(uid, source = None, *, usage_cache = None, subscription = _UNRESOLVED, lane = None, backfill = False, ready_usage_only = False)`

The funded-STT allowance, then the default-off unlimited_v2 backfill day cap.

``backfill`` marks an admission as historical/import work (the sync and batch
``backfill`` lanes). Only those admissions are capped; live listen and fresh
capture never pass it, so live capture is untouched. The cap is evaluated on
every managed backfill answer, independent of the legacy dispatch scope, so
the same refusal reaches sync and batch admission.

### `sync_admission(uid: str, seconds: float = 0, provider: Any = 'unknown', *, lane: str = 'sync', path: DispatchPath | None = None, backfill: bool = False) -> tuple[bool, str]`

``sync_allowed`` with the bounded DispatchReason surfaced for durable per-unit decisions.

### `sync_allowed(uid: str, seconds: float = 0, provider: Any = 'unknown', *, lane: str = 'sync', path: DispatchPath | None = None, backfill: bool = False) -> bool`

### `live_provider(provider, rate_index)`

Applied at actual provider constructors, including fallback constructors.

### `session_admission(fn)`

### `suppress_socket_audio(socket, data, start_sample = None)`

### `set_cap_capture(socket, data, spans)`

## Internal functions

### `_funded_allowance(uid, source = None, *, usage_cache = None, subscription = _UNRESOLVED, lane = None, ready_usage_only = False)`

### `_units_per_second(provider = 'deepgram')`

`@lru_cache(maxsize=16)`

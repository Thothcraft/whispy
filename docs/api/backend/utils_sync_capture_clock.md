# `utils.sync.capture_clock`

<small>`utils/sync/capture_clock.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/capture_clock.py)</small>

Shared capture-clock policy for sync upload admission.

Phone live-capture files are named after the START of the audio they hold
(app ``Wal.getFileNameByTimeStarts`` and ``MobileBatchBuffer.append``), so a
filename timestamp ahead of the server clock is phone-clock skew, not a
naming-semantics mismatch. Every admission check tolerates that skew through
the one bound owned here; stored/derived capture times clamp to server now so
skew can never break ordering or windows. Clearly broken early/future clocks
use receipt-clock placement with raw identity and explicit untrusted time.
Only the future batch extension uses ``receipt_clock``. Existing early-clock
placement and persisted documents remain unchanged.

Keep this module import-light: ``utils.request_validation`` imports it.

**`EARLIEST_CAPTURE_TIME`** = `datetime(2024, 1, 1, tzinfo=timezone.utc)`

**`CAPTURE_TIME_TRUST_FIELD`** = `'capture_time_trust'`

**`INVALID_CAPTURE_TIME_CODE`** = `'invalid_capture_time'`

**`INVALID_CAPTURE_TIME_DETAIL`** = `'Invalid sync file format: invalid timestamp'`


## class `CaptureTimeWindowError(ValueError)`

Filename capture-window violation, carrying the closed reason.

### `__init__(self, reason: SyncCaptureTimeReason)`

## class `SyncCaptureTimeRejected(HTTPException)`

Typed v2 400 for an inadmissible capture-time filename.

Subclasses ``HTTPException`` with the legacy detail so an uncaught raise
degrades to today's wire body; the v2 route catches it to add ``code``.

### `__init__(self)`

## Functions

### `maximum_future_skew_seconds() -> int`

How far ahead of the server clock an upload capture time may be.

### `early_capture_clamp_enabled() -> bool`

### `is_early_capture_time(capture_time: float) -> bool`

### `future_capture_clamp_enabled() -> bool`

### `is_implausible_future_capture_time(capture_time: float, *, now: float | None = None) -> bool`

### `is_receipt_clock_capture_time(capture_time: float, *, now: float | None = None) -> bool`

Clock policy for admitted work, independent of admission kill switches.

Pass the frozen receive time, never worker time: a queued future stamp must
stay untrusted even if the wall clock catches up before it is processed.

### `early_capture_clock_offsets(spans: list[tuple[str, float, float]], *, now: float, source_starts: dict[str, float] | None = None) -> dict[str, float]`

Place admitted reset-clock audio in raw order, ending at receipt time.

Invalid clocks prove order, not wall-clock gaps (two resets can be years
apart). Pack their durations together; keep raw keys and normal clocks.
Already accepted work keeps this policy after admission is switched off.
Source stamps order files; derivative stamps order pieces within a file.

### `capture_time_rejection(capture_time: datetime, *, now: Optional[datetime] = None, future_skew_seconds: Optional[int] = None, allow_early_clamp: bool = True) -> Optional[SyncCaptureTimeReason]`

The closed rejection reason for an implausible capture time, else ``None``.

Pre-2024 and beyond-tolerance future stamps use receipt-clock recovery under
their respective admission switches. Within-tolerance times retain skew
normalization. Explicit ``future_skew_seconds`` callers never recover a
future clock: their downstream paths cannot consume a receipt anchor.
``future_skew_seconds`` overrides the shared tolerance for callers that
keep a stricter pre-skew-admission contract (v1 staging rejects any
future time because nothing downstream of it normalizes skew).

### `clamp_capture_time(capture_time: float, *, now: Optional[float] = None, allow_early_clamp: bool = True) -> float`

Clamp an untrustworthy early or within-tolerance future stored time.

Identity callers retain raw times. Multi-file callers shift early spans
together with ``early_capture_clock_offsets`` to preserve duration/order.
Callers that already applied that admission offset can future-bound only
with ``allow_early_clamp=False``; unadmitted legacy clock scopes stay intact.

### `capture_clock_offset(max_file_end: float, *, now: Optional[float] = None) -> float`

The one server-clock normalization offset for an accepted request.

``max_file_end`` is the furthest file end the request claims, on the
capture (phone) clock; subtracting the returned offset moves the whole
request onto the server clock with its newest audio ending at ``now``.
Requests whose clock is behind the server (or on time) get 0. Temporal
comparisons against server-clock rows use shifted times; capture-time
identity, chunk and lineage keys keep the raw filename times.

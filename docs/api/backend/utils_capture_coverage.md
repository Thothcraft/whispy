# `utils.capture.coverage`

<small>`utils/capture/coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/coverage.py)</small>

Committed source-frame coverage authority; admission never reserves audio.

Only durable conversation writes may call record. Concurrent uncommitted
transcriptions are still fenced/deduplicated by the assignment transaction.

**`FLAG`** = `'CAPTURE_COVERAGE_MODE'`

**`SHADOW_SAMPLE_PERCENT`** = `5.0`

**`MAX_QUERY_RANGES`** = `32`

**`MAX_QUERY_FRAMES`** = `360000`


## Functions

### `normalized(ranges: list[FrameRange]) -> tuple[Span, ...]`

### `decide(ranges: list[FrameRange], records: list[CoverageRecord]) -> AdmitResult`

### `query(uid: str, key: CaptureKey, ranges: list[FrameRange]) -> AdmitResult`

### `admit(uid: str, key: CaptureKey, ranges: list[FrameRange], *, origin: CoverageOrigin) -> AdmitResult`

### `record(uid: str, key: CaptureKey, rec: CoverageRecord) -> None`

### `committed_events(uid: str, key: CaptureKey, ranges: list[FrameRange]) -> list[CaptureCommittedEvent]`

Custody receipts for exact secondary frames, naming the confirmed primary.

Consumers emit these only after a durable reconciliation, never on wall
overlap or an uncommitted candidate. No receipt escapes shadow or off.

## Internal functions

### `_ranges(spans) -> list[FrameRange]`

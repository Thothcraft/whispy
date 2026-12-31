# `utils.capture_evidence`

<small>`utils/capture_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture_evidence.py)</small>

S1 capture evidence identity and coverage; no storage or network dependencies.

Positions are integers in a declared source clock. A receipt is never inferred
from wall time, transcript text, or equality of packet boundaries.

**`MAX_ENVELOPE_BYTES`** = `4096`

**`MAX_SOURCE_RUNS`** = `32`


## class `Capability(str, Enum)`

- **`source_position`** = `'source_position'`
- **`stable_artifact`** = `'stable_artifact'`
- **`unknown`** = `'unknown'`

## class `Surface`

Decorators: `dataclass(frozen=True)`

- **`source_id`** = `str`
- **`installation_epoch`** = `str`
- **`uploader_id`** = `str | None`

## class `CaptureRoot`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`root_id`** = `str`
- **`surface`** = `Surface`

## class `Track`

Decorators: `dataclass(frozen=True)`

- **`root`** = `CaptureRoot`
- **`channel_id`** = `str`
- **`clock_epoch`** = `str`
- **`rate_hz`** = `int`
- **`clock_domain`** = `str`

### `__post_init__(self) -> None`

## class `Span`

Decorators: `dataclass(frozen=True, order=True)`

- **`start`** = `int`
- **`end`** = `int`

### `__post_init__(self) -> None`

## class `EvidenceUnit`

Decorators: `dataclass(frozen=True)`

- **`track`** = `Track`
- **`unit_id`** = `str`
- **`kind`** = `str`
- **`producer_revision`** = `str`
- **`source_span`** = `Span`
- **`payload_digest`** = `str`

### `__post_init__(self) -> None`

### `identity(self) -> tuple[str, ...]`

`@property`

## class `DeliveryVerdict(str, Enum)`

- **`novel`** = `'novel'`
- **`overlap`** = `'overlap'`
- **`replay`** = `'replay'`
- **`conflict`** = `'conflict'`

## class `SourcePositionMap`

Bounded source-frame to decoded-sample runs for one authenticated listen socket.

### `__init__(self, *, committed: bool = False) -> None`

### `accept(self, claim: dict | None, *, sample_start: int, sample_count: int, rate_hz: int, payload: bytes, receipt_wall_time: float | None = None) -> None`

### `snapshot(self, sample_ranges: Iterable[tuple[int, int]] | None = None) -> dict`

### `remember_transcripts(self, segments: Iterable[dict]) -> None`

### `committed_snapshot(self, conversation_id: str, segments: Iterable) -> dict | None`

### `acknowledge(self, conversation_id: str, snapshot: dict | None) -> None`

## Functions

### `digest(payload: bytes) -> str`

### `coverage_union(spans: Iterable[Span]) -> tuple[Span, ...]`

### `novel_coverage(incoming: Span, existing: Iterable[Span]) -> tuple[Span, ...]`

### `classify_delivery(incoming: EvidenceUnit, existing: Iterable[EvidenceUnit]) -> tuple[DeliveryVerdict, tuple[Span, ...]]`

Identity handles replay/conflict; spans separately account for novel media.

Callers must only compare units within the same track. Alternative transcript
renditions can share a source span without being delivery duplicates.

### `envelope(unit: EvidenceUnit, *, capability: Capability = Capability.source_position) -> dict`

### `bounded_envelope(payload: dict) -> dict`

Never claim complete coverage when the piggyback write exceeds S1's cap.

### `evidence_field(evidence: object, name: str)`

Read one receipt field from either the stored mapping or its model.

### `ledger_bound_incomplete(evidence: object) -> bool`

True when an 'incomplete' receipt states a ledger bound, not observed loss.

Two receipt shapes say 'incomplete' without any observed audio gap. The
live committed proof latches 'incomplete' once its in-process run ledger
evicts its oldest runs — runs cap at 30 seconds each and only 32 are
kept, so a continuous capture grows a new run every 30 seconds and any
capture beyond ~16 minutes latches the flag even with zero gaps, zero
conflicts, and a complete lifetime. Observed loss never takes the committed shape:
missing claims and conflicting ordinals fail the snapshot to None before
an envelope exists. Sync receipts keep 'incomplete' meaning real missing
frames (intake compares decoded frames against the claimed count), and the
bounded_envelope overflow stub can replace such a sync receipt, so an
overflow stub is never treated as a ledger bound.

### `unknown_envelope(reason: str, *, origin: str) -> dict`

Unbounded unknown reasons stay explicit; capability abstains.

### `parse_live_frame(payload: dict, byte_length: int) -> dict | None`

Validate the optional control record against its immediately following audio frame.

### `parse_sync_file_claims(value: str | None, filenames: Iterable[str]) -> dict[str, dict]`

Validate a bounded, versioned upload header; absent/invalid claims abstain.

### `validate_sync_file_claims(files: object, filenames: Iterable[str]) -> dict[str, dict]`

Validate parsed claims without reapplying the HTTP wire-byte budget.

HTTP parsing can normalize UUID spellings into longer canonical strings.
Revalidation shares the exact schema and basename checks, not a new wire
representation of metadata already admitted at the boundary.

### `decoded_frame_map(claim: dict, frame_samples: list[int], *, wav_rate_hz: int, wav_channels: int) -> dict | None`

Anchor decoded WAV samples to original frame ordinals, including a truncated prefix.

### `source_coordinate(frame_map: dict, sample: int) -> tuple[int, int] | None`

### `sync_segment_receipt(frame_map: dict, *, wav_sample_start: int, wav_sample_end: int, segment_id: str) -> dict | None`

Map a derivative STT span back through VAD and decode to WAL frame offsets.

### `merge_track_receipts(existing: Iterable[object], incoming: Iterable[object]) -> dict`

Keep each contributor once; overflow is an explicit incomplete receipt.

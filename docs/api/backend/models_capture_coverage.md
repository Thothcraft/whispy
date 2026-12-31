# `models.capture_coverage`

<small>`models/capture_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/capture_coverage.py)</small>

Contract for the capture coverage ledger (refactor lane L1; listen side L4).

One authority answers "has this stretch of audio already been transcribed into a
conversation?". Positions are S1 source-frame ordinals within a capture key, never
wall clock and never speaker labels.

## class `CaptureKey(BaseModel)`

Identifies one capture stream; the same fields as S1 ``CaptureEvidenceMetadata``.

- **`capture_root`** = `str`
- **`channel`** = `str`
- **`clock_epoch`** = `str`
- **`device_id`** = `Optional[str]`
- **`recording_session_id`** = `Optional[str]`

## class `FrameRange(BaseModel)`

- **`start`** = `int`
- **`end`** = `int`

### `length(self) -> int`

`@property`

## class `CoverageRecord(BaseModel)`

- **`conversation_id`** = `str`
- **`origin`** = `CoverageOrigin`
- **`ranges`** = `List[FrameRange]`

## class `AdmitResult(BaseModel)`

What an intake path may transcribe: only ``uncovered``. ``basis`` says how it was decided.

- **`uncovered`** = `List[FrameRange]`
- **`covered`** = `List[FrameRange]`
- **`covering_conversation_id`** = `Optional[str]`
- **`basis`** = `AdmitBasis`

## class `CaptureCommittedEvent(BaseModel)`

Listen socket event: the server durably holds this range in ``conversation_id``.

Clients release custody for exactly the named range (app CUSTODY.md, invariant 2).

- **`type`** = `Literal['capture_committed']`
- **`conversation_id`** = `str`
- **`capture_root`** = `str`
- **`channel`** = `str`
- **`clock_epoch`** = `str`
- **`recording_session_id`** = `Optional[str]`
- **`source_start`** = `int`
- **`source_end`** = `int`

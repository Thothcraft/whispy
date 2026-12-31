# `utils.stt.transcript_admission`

<small>`utils/stt/transcript_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/transcript_admission.py)</small>

One deterministic hallucination admission policy for live and sync transcripts.

Audit receipts contain rule/version, source and a hash of the segment identity and
span, never text, account identity, or speaker identity. Shadow changes no segment.

**`VERSION`** = `1`

**`T`** = `TypeVar('T')`

**`_BLOCKLIST`** = `frozenset(('[blank_audio]', '[silence]', '[no speech]', '(silence)', '[music]'))`

**`_CREDITS`** = `re.compile('^(?:caption\\s+credit\\s+for|(?:subtitles?|captions?)\\s+(?:by|provided by|created by)|subtitl(?:es|ing)\\s+`

**`_SENTENCES`** = `re.compile('[.!?。！？]+')`


## class `AdmissionReceipt`

Decorators: `dataclass(frozen=True)`

- **`fingerprint`** = `str`
- **`rule`** = `str`
- **`origin`** = `Origin`
- **`dropped`** = `bool`
- **`version`** = `int`

## class `AdmissionState`

Session-local repetition evidence; retains only a digest and bounded scalars.

Decorators: `dataclass`

- **`signature`** = `str | None`
- **`count`** = `int`
- **`previous_end`** = `float | None`
- **`previous_id`** = `str | None`

### `repeated(self, segment: Any) -> bool`

## Functions

### `hallucination_rule(segment: Any) -> str | None`

### `filter_admission(uid: str, segments: Sequence[T], *, origin: Origin, state: AdmissionState | None = None) -> tuple[list[T], list[AdmissionReceipt]]`

### `admit_segments(uid: str, segments: Sequence[T], *, origin: Origin, state: AdmissionState | None = None) -> list[T]`

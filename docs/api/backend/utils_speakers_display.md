# `utils.speakers.display`

<small>`utils/speakers/display.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/display.py)</small>

The presentation boundary: raw voice identities never become names or prompt keys.

Keep storage and correction IDs untouched. Build once from the whole conversation
(or episode) before selecting excerpts. Names require segment bindings or the
speaker-evidence policy's label-eligible decision; roster candidates are not labels.

**`MAX_UNNAMED_VOICES`** = `8`

**`MIN_VOICE_SECONDS`** = `3.0`


## class `DiarizationLabel`

Opaque storage identity; explicit raw_for_transport is only for wire adapters.

Decorators: `dataclass(frozen=True, repr=False)`

- **`raw_for_transport`** = `int | str | None`
- **`scope`** = `str | None`

### `__str__(self) -> str`

### `__repr__(self) -> str`

## class `DisplayParticipant`

Decorators: `dataclass(frozen=True)`

- **`key`** = `str`
- **`label`** = `str`
- **`name`** = `str | None`
- **`countable`** = `bool`
- **`speech_seconds`** = `float`

## class `DisplayParticipants`

### `__init__(self, rows: Sequence[Any], participants: list[DisplayParticipant], voice_order: Sequence[str] = ()) -> None`

### `for_segment(self, row: Any) -> DisplayParticipant`

### `label(self, row: Any) -> str`

## Functions

### `field(row: Any, key: str, default: Any = None) -> Any`

### `outline_speaker_labels(segments: Sequence[Mapping[str, Any]]) -> list[str]`

Use stretch-local prompt labels without treating abstentions as voices.

### `prompt_speaker_map(transcript: str, mapping: Mapping[Any, str | None]) -> tuple[str, dict[str, str | None]]`

Normalize legacy callers at the prompt boundary; numeric map keys are storage IDs.

### `sanitize_speaker_text(text: str) -> str`

Generated prose and replayed state cannot reintroduce old numeric placeholders.

### `evidence_voice_keys(evidence: Any) -> dict[str, str]`

One safe keyspace for both transcript turns and the separate evidence packet.

### `display_participants(segments: Sequence[Any], *, names: Mapping[str, str] | None = None, owner_name: str = 'You', evidence: Any = None, resolution: Any = None, voice_order: Sequence[str] | None = None, display_scope: str | None = None, allow_automatic_names: bool = True, defer_short_voices: bool = False) -> DisplayParticipants`

Resolve names, small first-appearance labels and bounded unknown voices once.

With defer_short_voices, unknown voices take no ordinal/ledger slot until
five seconds of non-overlapping placed speech (or acoustic cluster evidence).
This is display qualification, never acoustic proof that two voices are one.
Unknown voices count only with resolved/capture evidence. At >8 unknown
clusters retain up to seven with >=3 speech seconds, collapse the rest into
Others, and emit one counter per projection. This is a display mitigation,
never an acoustic merge or a change to stored identity/correction keys.

### `developer_speaker_names(segments: Sequence[Any], *, names: Mapping[str, str], owner_name: str) -> list[str]`

Preserve released developer API values while UI/MCP use display_participants.

Named contacts do not consume unknown-label slots in this wire contract.
Raw speaker IDs remain transport keys, never interpolated into a name.

## Internal functions

### `_seconds(row: Any) -> float`

### `_clean_name(name: Any) -> str | None`

### `_projection_key(row: Any) -> tuple`

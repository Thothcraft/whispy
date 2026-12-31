# `utils.transcription_allowance`

<small>`utils/transcription_allowance.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/transcription_allowance.py)</small>

Resolved transcription budget shared by enforcement and the subscription snapshot.

## class `TranscriptionAllowance`

The one answer to "may this user's audio be transcribed on Omi's managed STT right now?".

``mode`` is what the client should open: ``managed`` (Omi-billed socket),
``on_device`` (no managed minutes to spend — the plan's are used up, the
subscription is not active, or the answer could not be resolved; the local
engine is free on every plan), or ``blocked`` (nothing opens).
``remaining_seconds`` is ``None`` when the allowance is unlimited (unlimited plans, BYOK, reviewers), else the managed seconds
left this month. ``reason`` is a low-cardinality label for logs and tests.

Decorators: `dataclass(frozen=True)`

- **`mode`** = `str`
- **`remaining_seconds`** = `Optional[int]`
- **`reason`** = `str`
- **`limit_seconds`** = `Optional[int]`
- **`remaining_units`** = `Optional[float]`
- **`budget_units`** = `Optional[float]`

### `managed(self) -> bool`

`@property`

### `as_dict(self) -> Dict[str, Any]`

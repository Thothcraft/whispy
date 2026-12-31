# `utils.speaker_display`

<small>`utils/speaker_display.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_display.py)</small>

Small label alphabet for participant displays and stretch outline prompts.

Originally introduced by the live-speaker-names lane. Renderers must use the
participants authority so identity evidence and count sanity cannot be bypassed.

## class `SpeakerLabeler`

Assigns dense "Speaker A/B/..." labels to unnamed voice keys, first appearance order.

### `__init__(self, render: Callable[[int], str] | None = None) -> None`

### `label(self, key: Hashable) -> str`

## Functions

### `voice_key(segment: Any) -> tuple[Optional[Any], Optional[Any]]`

Legacy scoped wire-identity helper; renderers use display_participants.

## Internal functions

### `_column(index: int) -> str`

0 -> A ... 25 -> Z, 26 -> AA (spreadsheet columns keep labels small past 26 voices).

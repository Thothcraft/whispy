# `utils.conversations.relevance_media`

<small>`utils/conversations/relevance_media.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_media.py)</small>

I/O adapter for media/noise classification before notes; no paid shadow work.

**`SHADOW_SAMPLE_PERCENT`** = `5.0`


## Functions

### `classify_for_processing(uid: str, conversation: Any, *, user_kept: bool = False) -> ContentDecision | None`

Shadow reads evidence and counts only. Serve sets the optional wire field.

Call after speaker resolution, before any relevance/notes model. No screen or
speaker text, account identifiers or exception payloads enter diagnostics.

### `minimum_for_processing(uid: str, conversation: Any, *, user_kept: bool = False)`

Integrator seam: deterministic title, no notes or generated action items.

Returns None for every shadow/off user. Preserve history visibility; this
helper never uses elapsed duration as a relevance-discard reason.

## Internal functions

### `_observe_reason(uid: str, reason: str) -> None`

### `_observe_owner_media(uid, decision, screen_rows, start, end) -> None`

### `_speaker_evidence(uid: str, conversation_id: str)`

### `_screen_rows(uid: str, start, end)`

### `_boundaries(uid: str)`

### `_record_boundaries(uid: str, signals)`

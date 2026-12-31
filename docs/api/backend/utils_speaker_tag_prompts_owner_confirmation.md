# `utils.speaker_tag_prompts.owner_confirmation`

<small>`utils/speaker_tag_prompts/owner_confirmation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_tag_prompts/owner_confirmation.py)</small>

Pure, server-bound evidence for one excerpt-only owner question.

Stored diagnostic distances are not pooled distances. The serving boundary must
supply embeddings of these complete windows; identities never rank a question.

**`FIELD`** = `'owner_confirmation_prompt'`

**`MIN_SECONDS`** = `5.0`

**`MAX_SECONDS`** = `10.0`

**`MAX_CONSTITUENTS`** = `16`


## class `StaleOwnerConfirmation(ValueError)`

The played evidence no longer authorizes an answer.

## Functions

### `label_identity(segment: Mapping[str, Any]) -> str`

### `baseline_origin(segments: Sequence[Mapping[str, Any]]) -> str`

### `normalized_segments(conversation: Mapping[str, Any]) -> list[dict]`

### `fingerprint(conversation: Mapping[str, Any]) -> str`

### `source_key(segment: Mapping[str, Any]) -> str`

### `voice_key(segment: Mapping[str, Any]) -> tuple`

### `validate_window(conversation: Mapping[str, Any], ids: Sequence[str], start: float, end: float) -> list[dict]`

### `binding_for(conversation: Mapping[str, Any], prompt: SpeakerTagPrompt) -> dict`

### `validate_binding(conversation: Mapping[str, Any], prompt_id: str, evidence_id: str, segment_ids: Sequence[str] | None = None, *, require_played: bool = False) -> dict`

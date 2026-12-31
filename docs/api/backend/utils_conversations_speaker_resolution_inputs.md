# `utils.conversations.speaker_resolution_inputs`

<small>`utils/conversations/speaker_resolution_inputs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_resolution_inputs.py)</small>

Receipt, measured-audio and authoritative-partition inputs for conversation speaker resolution.

## Functions

### `started_at(conversation: Conversation) -> Optional[float]`

### `manifest_span_load(audio_file: Any) -> int`

### `manual_speakers(receipt: Mapping[str, Any]) -> Dict[int, Identity]`

A receipt key labeled neither owner nor person stays its own voice.

### `measured_embedding_seconds(segments, vectors, keys, clip_seconds, placements, max_clip_seconds)`

Old unmeasured cache entries and reused PCM add no owner evidence.

### `batch_provider_keys(segments: list[TranscriptSegment]) -> dict[str, tuple[str, int]]`

Retain a prior conversation partition when optional unit markers disappear.

Every original must-link stays inside one prior group. Distinct prior groups
become cannot-links, a conservative strengthening of the original graph.
Use that snapshot for the entire affected scope, never mix partial unit
markers with a snapshot that could split one of its already resolved voices.

### `transcript_membership(segments) -> str`

Identity-independent completion key: appends, merges and text edits revoke it.

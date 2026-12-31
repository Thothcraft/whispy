# `utils.conversations.relevance_salience`

<small>`utils/conversations/relevance_salience.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_salience.py)</small>

Home salience is a presentation decision, never a relevance discard.

Model background votes require current evidence of owner absence. Missing identity
is not silence. Minimum rows additionally need positive noise/media evidence.

**`MAX_NOISE_CLIP_SECONDS`** = `20`

**`MAX_REPETITION_CHARS`** = `400`


## Functions

### `repetitive_clip(segments: Sequence[Any]) -> bool`

A repeated phrase covering the entire clip, including a truncated final repeat.

Ignore punctuation/spacing across scripts, never infer language or classify
ordinary short speech. Bound the work and require at least two full repeats.

### `minimum_is_background(conversation: Any, structured: Any, evidence: SpeakerEvidence | None) -> bool`

Do not turn a compute floor, an unknown identity or a short moment into noise.

### `finalize_salience(structured: Any, conversation: Any, evidence: SpeakerEvidence | None) -> Any`

All notes arms and minimum paths share this last presentation gate.

Even a likely acoustic owner candidate or legacy positive owner label protects
speech. This includes every multi-turn owner dialogue, regardless of topic.
Negative legacy labels cannot establish owner absence.

### `get_evidence(uid: str | None, conversation_id: str | None) -> SpeakerEvidence | None`

The L2 evidence read, fail-open: an unavailable read leaves the model's vote to the guards.

### `finish_home_salience(uid: str, structured: Any, conversation: Any, *, user_kept: bool = False) -> Any`

Finalize after notes reuse and minimum paths, before completed persistence.

Only candidate background rows need the evidence read; normal highlights incur no I/O.

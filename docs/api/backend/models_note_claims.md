# `models.note_claims`

<small>`models/note_claims.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/note_claims.py)</small>

Pure validation of claim spans against the current note projection.

## Functions

### `current_note_claims(structured: Any) -> list[Any]`

Return claims still present in a Structured note or serialized projection.

Preserve exact text and attribution; never mutate the note or read storage.
Targets are JSON pointers to visible string fields, not claim metadata.

### `claim_references_segment(claim: Any, segment_id: str) -> bool`

Whether persisted claim evidence depends on an edited speech segment.

### `compact_claim_projection(claims: list[dict]) -> list[dict]`

Omit absent optional source metadata from detail responses, without new reads.

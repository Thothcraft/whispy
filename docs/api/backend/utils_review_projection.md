# `utils.review_projection`

<small>`utils/review_projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/review_projection.py)</small>

Post-commit search convergence for reversible Review conversation edits.

## Functions

### `sync_conversations(uid, edits, *, firestore_client)`

### `sync_transcript_chunks(uid, conversation_id, *, firestore_client)`

Rebuild only this conversation's transcript vectors from its projection.

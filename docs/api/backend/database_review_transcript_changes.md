# `database.review_transcript_changes`

<small>`database/review_transcript_changes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_transcript_changes.py)</small>

Atomic summary edits, immutable speech overlays, journal and overlay Undo.

## class `_AlreadySettled(Exception)` *(internal)*

## Functions

### `record_change(uid, change, patch, corrections, *, edit_key, expected_records, expected_document, authority = 'dream', firestore_client = None)`

### `set_undone(uid, change_id, undone)`

### `edit_user_segment(uid, conversation_id, segment_id, text, *, firestore_client = None)`

Existing signed-in manual edit API, with encrypted overlay and atomic Undo.

Source references and client projections are invalidated in the same commit.
A concurrent correction is retried from the latest projection, preserving
corrections on other segments. This explicit owner action works with Review
disabled; autonomous Dream still requires the Review gate.

# `utils.conversations.late_meeting_notes`

<small>`utils/conversations/late_meeting_notes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/late_meeting_notes.py)</small>

Refresh only notes when approved screen evidence arrives after a blind note.

## Functions

### `async refresh_notes_after_evidence(uid: str, conversation_id: str) -> None`

No memory, app, embedding, enrollment, or learning work from this refresh.

Admission is the SCREEN_EVIDENCE trigger itself (KEEP relevance policy);
the retired rich-context env flag no longer gates the refresh.

## Internal functions

### `_claim(uid, conversation_id, marker_at, fingerprint)`

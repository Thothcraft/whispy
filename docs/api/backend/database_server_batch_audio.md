# `database.server_batch_audio`

<small>`database/server_batch_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/server_batch_audio.py)</small>

Committed original-audio content and bounds for server batch capture.

## Functions

### `note_server_batch_audio(uid: str, conversation_id: str, start: float, end: float, *, firestore_client = None, producer_token: str | None = None) -> bool`

Retain audio-only content after a committed original-audio window.

Window/reconnect bounds merge monotonically in the same transaction that
fences empty cleanup. No per-frame reads or transcript fields are added.

### `close_server_batch_audio(uid: str, conversation_id: str, *, firestore_client = None, producer_token: str | None = None) -> bool`

Publish the archive-close barrier before empty cleanup or batch handoff.

### `note_server_batch_audio_received(uid: str, conversation_id: str, *, firestore_client = None, producer_token: str | None = None) -> bool`

Fence lease cleanup once the first frame is buffered, even before commit.

### `claim_server_batch_lane(uid: str, conversation_id: str, *, language: str, firestore_client = None) -> dict | None`

Atomically promote a recording; an existing durable claim is never reset.

# `utils.conversations.no_speech_restore`

<small>`utils/conversations/no_speech_restore.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/no_speech_restore.py)</small>

Lifecycle-owned no-speech restore, independent of audio/secret dependencies.

This is the restore part of lifecycle.py's public boundary. Only the matching
storage generation may become visible again; restoration admits no cloud work.

## Functions

### `restore_no_speech_capture(uid: str, conversation_id: str, *, expected_closed_revision: str, run_id: str, firestore_client: Any = None) -> None`

Restore only the unchanged generation this run closed.

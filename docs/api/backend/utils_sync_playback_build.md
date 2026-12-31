# `utils.sync.playback_build`

<small>`utils/sync/playback_build.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/playback_build.py)</small>

One immutable conversation artifact per manifest, including stamp-retry recovery.

## Functions

### `superseded_while_locked(payload: dict) -> bool`

### `ensure_conversation_artifact(uid: str, conversation_id: str, audio_files: list[dict[str, Any]], started_at: float, fingerprint: str, *, strict_sources: bool = False, conversation: dict[str, Any] | None = None) -> tuple[int, list[dict[str, Any]]]`

## Internal functions

### `_has_recording_pieces(conversation: dict[str, Any] | None) -> bool`

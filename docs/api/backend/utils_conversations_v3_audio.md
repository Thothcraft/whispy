# `utils.conversations.v3.audio`

<small>`utils/conversations/v3/audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/audio.py)</small>

Owner-checked recording audio aliases and window-exact conversation playback artifacts.

## Functions

### `resolve(uid, conversation, audio_file)`

### `playback_snapshot(uid, conversation) -> dict[str, Any]`

Resolve current owner-scoped pieces, including deletion/source revisions.

Missing pieces do not authorize playing their covering file. They contribute
an absent marker to the fingerprint, so their arrival self-heals the cache.

### `build_artifact(uid, conversation)`

### `subtract_spans(start, end, deleted)`

## Internal functions

### `_resolve(uid, conversation, audio_file)`

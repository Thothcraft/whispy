# `utils.batch_pipeline.voice_evidence`

<small>`utils/batch_pipeline/voice_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/voice_evidence.py)</small>

Temporary sync-off speaker evidence, isolated from audio_files and durable caches.

## Functions

### `unavailable()`

### `prepare(projector, item, binding, conversation_id)`

Called after fenced projection and before enrichment or audio cleanup.

### `load_vectors(uid, conversation, deadline, *, store = None, artifacts = None)`

Every read rechecks binding/generation/expiry; no audio or cache fallback.

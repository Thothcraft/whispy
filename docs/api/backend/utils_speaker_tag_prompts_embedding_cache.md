# `utils.speaker_tag_prompts.embedding_cache`

<small>`utils/speaker_tag_prompts/embedding_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_tag_prompts/embedding_cache.py)</small>

Bounded owner-encrypted excerpt evidence, purged with conversation audio.

One object per conversation, at most 16 PCM-digest entries, each usable for
12 hours. Stored vectors never enter generic Redis JSON. Storage shares the
private evidence cache's encryption and account-deletion write fence.

**`TTL_SECONDS`** = `12 * 60 * 60`

**`MAX_DIMENSIONS`** = `4096`

**`MAX_BYTES`** = `2 * 1024 * 1024`


## Functions

### `load(uid: str, conversation_id: str) -> dict`

### `save(uid: str, conversation_id: str, entries: dict) -> None`

## Internal functions

### `_bounded(entries: dict, now: float) -> dict`

### `_source_live(uid: str, conversation_id: str) -> bool`

# `utils.conversations.final_pass_sync`

<small>`utils/conversations/final_pass_sync.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/final_pass_sync.py)</small>

Sync/WAL adapter for the shared triage, diarizer and assignment seam.

**`_RESERVE_SCRIPT`** = `"\nlocal audio = tonumber(redis.call('hget', KEYS[1], 'audio_ms') or '0')\nlocal calls = tonumber(redis.call('hget', KEY`


## Functions

### `run_sync_final_pass(uid, audio, words, segments, cache, *, scope, owner_reserved)`

## Internal functions

### `_reserve_budget(seconds)`

Charge every attempt before embeddings/GPU work; retries never bypass it.

### `_skipped_budget()`

### `_run_sync_final_pass(uid, audio, words, segments, cache, *, scope, owner_reserved)`

Reuse the one matching/storage WAV download; do not fetch another URL.

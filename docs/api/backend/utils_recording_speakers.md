# `utils.recording_speakers`

<small>`utils/recording_speakers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/recording_speakers.py)</small>

Explicit naming across a recording; never joins embeddings or different scopes.

Episode membership and indexed scopes are augmented by bounded legacy
origin/session queries. Completeness requires creation-time index provenance;
later index repairs cannot certify a legacy lineage. No migration is needed.

## Functions

### `members(uid, conversation_id, *, episode_id = None, extra_scopes = ())`

### `transcript(uid, conversation_id)`

### `assign(uid, conversation_id, body: RecordingSpeakerRequest, background_tasks, *, episode_id = None)`

### `recording_carry(uid, previous, active_scope)`

Use the latest scoped decisions even when the last member has no such voice.

## Internal functions

### `_current_conversation(uid, conversation_id)`

### `_recorded_start(row)`

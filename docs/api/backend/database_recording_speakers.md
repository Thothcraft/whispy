# `database.recording_speakers`

<small>`database/recording_speakers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/recording_speakers.py)</small>

Bounded recording discovery, scoped assignments, and encrypted rollover decisions.

## Functions

### `read(uid, scope)`

### `prepare(transaction, client, uid, conversation, expected_voices, decided_at)`

Read before side-effect writes; return encrypted documents to stage last.

### `validate_selection(current, expected_voices)`

Fence stale ids and scope joins once per voice, before any transaction writes.

### `prepare_assignment(transaction, client, uid, current, segments, receipt, expected_voices, decided_at, recording_voice_defaults)`

### `scope_conversation_ids(uid, scopes, *, firestore_client = None)`

Bounded UID-local candidates, including hidden ids so coverage cannot omit them.

### `legacy_recording_conversation_ids(uid, origin_id, *, firestore_client = None)`

Bounded origin lookup plus the first generation's pre-origin session stamp.

Session ids rotate on rollover, so session equality alone cannot establish
complete recording coverage. Retain hidden ids as evidence of exclusions.

### `same_assignment(transaction, client, uid, current, expected_voices, intent)`

A retry of an already committed decision earns no new receipt or learning job.

## Internal functions

### `_ref(client, uid, scope)`

# `database.recurring_voices`

<small>`database/recurring_voices.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/recurring_voices.py)</small>

Sealed private recurring profiles; bounded direct-document transactions only.

**`INDEX`** = `'speaker_recurring_voices'`

**`COLLECTION`** = `'speaker_recurring_voices'`

**`PRIVACY_VERSION`** = `'speaker_auto_enroll_privacy_version'`


## Functions

### `seal(uid, voice_id, profile)`

### `open_profile(uid, voice_id, blob)`

### `read_profiles(transaction, user, owner)`

### `write_profiles(transaction, user, owner, profiles)`

### `checkpoint(uid, conversation_id, *, receipt = None, firestore_client = None)`

### `learn(uid, conversation, centroids, prints, expected, *, owner_reserved = False, firestore_client = None)`

### `prepare_retraction(transaction, user, owner, *, conversations = None, person_id = None, clear = False)`

Read phase for existing deletion/consent transactions; never defer cleanup.

### `active_ids(transaction, user)`

Read current authority in the caller's transaction, before any writes.

### `suggestable_ids(uid, *, firestore_client = None)`

Current retained authority, never a cached segment marker alone.

## Internal functions

### `_aad(uid, voice_id)`

### `_index(owner)`

### `_source_token(source)`

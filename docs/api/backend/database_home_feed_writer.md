# `database.home_feed_writer`

<small>`database/home_feed_writer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/home_feed_writer.py)</small>

No-I/O Home projection coverage fence at the existing atomic Commit boundary.

Content remains on owning documents. episode_links contains content-free dirty
receipts so explicit preparation can reconcile hard deletes without scanning
history. Result positions and source preconditions belong to the existing fence.

**`CONTROL`** = `'home_feed_control'`

**`SCHEMA`** = `1`

**`SAFE_FIELDS`** = `frozenset({'updated_at', 'last_speech_at', 'last_activity_at', 'member_activity', 'processing_admitted_at', 'processing_`


## Functions

### `suppress_during_account_erasure(fn)`

### `affects_home(write)`

### `augment_home_writes(writes)`

### `bulk_erasure_scope(fn)`

## Internal functions

### `_parts(write)`

### `_policy_owner(write)`

### `_patch(path, values)`

### `_bulk_erasure_scope(request, kwargs)`

`@contextmanager`

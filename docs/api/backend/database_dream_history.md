# `database.dream_history`

<small>`database/dream_history.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dream_history.py)</small>

Owner-scoped history references and counts, never decrypted content scans.

**`COLLECTIONS`** = `('conversations', 'action_items', 'people', 'memory_items')`


## Functions

### `history_collection(uid, collection, *, firestore_client = None)`

### `history_page(uid, collection, *, after = None, limit = 40, firestore_client = None)`

### `history_count(uid, collection, *, firestore_client = None)`

### `history_from_key(uid, collection, key, *, firestore_client = None)`

### `review_id(ref)`

### `review_states(uid, refs, *, firestore_client = None)`

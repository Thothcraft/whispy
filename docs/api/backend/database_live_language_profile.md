# `database.live_language_profile`

<small>`database/live_language_profile.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/live_language_profile.py)</small>

Small rolling projection of confidently classified live STT languages.

**`FIELD`** = `'live_stt_language_sessions'`

**`MAX_SESSIONS`** = `20`

**`MAX_CODES`** = `16`

**`MAX_COUNT`** = `10000`

**`_CACHE`** = `CachePolicy(namespace='live_stt_language_sessions', version=1, ttl_seconds=120)`


## Functions

### `get_live_language_sessions(uid: str, *, firestore_client: Any = None) -> list[dict[str, int]]`

### `append_live_language_session(uid: str, counts: dict[str, int], *, firestore_client: Any = None) -> bool`

## Internal functions

### `_clean_counts(value: Any) -> dict[str, int]`

### `_clean_sessions(value: Any) -> list[dict[str, int]]`

### `_append_transaction(transaction: Any, user_ref: Any, counts: dict[str, int]) -> bool`

`@transactional`

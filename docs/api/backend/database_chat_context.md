# `database.chat_context`

<small>`database/chat_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_context.py)</small>

Encrypted, versioned shaped-context state and owner-scoped summary source pages.

## class `ChatContextStore`

### `__init__(self, *, messaging = None)`

### `load_for_turn(self, uid, session_id)`

### `validate_for_turn(self, uid, session_id, state, timeout)`

### `assert_access(self, uid, session_id)`

### `load(self, uid, session_id)`

### `save(self, uid, session_id, state, expected_revision)`

### `source_page(self, uid, session_id, before_id, cursor = None, limit = 40)`

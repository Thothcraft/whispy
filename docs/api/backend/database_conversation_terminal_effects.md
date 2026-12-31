# `database.conversation_terminal_effects`

<small>`database/conversation_terminal_effects.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_terminal_effects.py)</small>

Refresh derived visibility only after a terminal transaction commits.

## Functions

### `stage_terminal_visibility_refresh(uid: str, conversation_id: str) -> None`

### `refresh_terminal_visibility_after_commit(operation)`

Collect retry-attempt effects; publish them only after successful return.

A fenced retry can cause a harmless extra refresh. Failed transactions
never invalidate, and retries cannot publish a new generation before commit.

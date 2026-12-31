# `database.chat_history_window`

<small>`database/chat_history_window.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_history_window.py)</small>

Pure cache-aligned history window policy.

**`CHAT_HISTORY_BASE_VISIBLE_MESSAGES`** = `10`

**`CHAT_HISTORY_APPEND_EPOCH_MESSAGES`** = `8`


## Functions

### `cache_aligned_history_limit(total_visible_messages: int) -> int`

Return a bounded history size whose start moves only at epoch boundaries.

A fixed newest-N window changes at the front on every chat turn, invalidating
Anthropic's cumulative message-prefix cache. This policy keeps at least the
existing ten-message continuity window and lets it grow append-only for eight
messages before resetting to ten. The request therefore carries 10..17
messages, never less history than before and never an unbounded transcript.

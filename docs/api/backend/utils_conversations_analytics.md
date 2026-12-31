# `utils.conversations.analytics`

<small>`utils/conversations/analytics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/analytics.py)</small>

Per-conversation speaker analytics (issue #4481).

Fireflies-style stats for a single conversation: for each speaker, their talk time,
word count, and words per minute, plus the conversation totals. The aggregation is
pure (no I/O) so it is fully unit-tested; the router supplies the conversation and a
person_id -> name map.

## Functions

### `build_conversation_analytics(conversation, names: Dict[str, str]) -> ConversationAnalytics`

Compute per-speaker talk time, word count, and words per minute for a
conversation, plus the conversation totals. Speakers are ordered by talk time.

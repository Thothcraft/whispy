# `utils.feedback`

<small>`utils/feedback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/feedback.py)</small>

Shared write path into the feedback ledger.

Three separate endpoints rate a chat message (mobile legacy, mobile v2,
desktop) and each already had its own persistence. Rather than teach each one
how to build a ledger row, they all call ``record_chat_message_feedback``,
which looks the message up once and captures the coordinates the daily report
needs: which session the turn belonged to, when it happened, and which prompt
revision produced it.

Capturing coordinates at write time is the point. Without them the report job
would have to scan a user's whole message history to locate a rated turn, which
is both slow and — on a collection this size — expensive enough to matter.

## Functions

### `record_chat_message_feedback(uid: str, message_id: str, value: int, *, surface: FeedbackSurface = FeedbackSurface.chat_text, reason: Optional[str] = None, comment: Optional[str] = None, platform: Optional[str] = None, app_version: Optional[str] = None, app_build: Optional[str] = None) -> Optional[str]`

Append a chat-message rating to the ledger. Returns the event id or None.

Best-effort by design: the caller has already persisted the rating itself,
so this never raises and never fails the user's request.

### `record_conversation_summary_feedback(uid: str, conversation_id: str, value: int, *, reason: Optional[str] = None, comment: Optional[str] = None) -> Optional[str]`

### `record_memory_feedback(uid: str, memory_id: str, keep: bool) -> Optional[str]`

Record a memory keep/discard verdict.

Discarding a memory is the memories list's thumbs-down. Until now it only
set ``user_review: False`` on the memory document — a mutable flag with no
timestamp, so "which memories were rejected yesterday" had no answer. The
ledger row gives that verdict a time and puts it in the same report as
every other negative signal.

## Internal functions

### `_attr(message, key: str)`

Read a field off a Message model or the raw dict, whichever we got.

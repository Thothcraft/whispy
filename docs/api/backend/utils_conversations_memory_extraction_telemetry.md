# `utils.conversations.memory_extraction_telemetry`

<small>`utils/conversations/memory_extraction_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/memory_extraction_telemetry.py)</small>

Product-analytics telemetry for transcript-conversation memory extraction.

Attempts the ``Conversation Memories Extracted`` PostHog event at most once after
a durable successful persistence result on the server-side transcript-memory path
(the path that previously wrote memories to the database but fired no analytics
event). Bounded dimensions only: a closed memory-count bucket and closed
``source``/``path`` enums. It never carries the conversation id, memory text,
transcript content, prompts, provider payloads, exception strings, or user
identifiers in the event properties — the analytics identity is the ``uid``,
passed as the PostHog ``distinct_id`` (mirrors ``utils/integration_telemetry``).

Emission contract (see ``process_conversation.extract_memories``):

* **Zero extraction** — the extraction paths return ``count == 0`` and no event
  is emitted (no false success).
* **Persistence failure** — emission runs only after the durable write returned
  successfully; a raised exception propagates and the event is skipped.
* **Retry / idempotency** — at most one analytics delivery attempt per
  ``(uid, conversation_id)`` across retries/re-finalization. The emit atomically
  creates a permanent Firestore marker under the authoritative conversation
  document; there is no cache TTL or eviction window. If that durable claim
  cannot be consulted, telemetry is skipped (fail closed) while extraction keeps
  running. ``conversation_id`` is used only for the internal marker path — it
  never appears in PostHog properties.

The event is intentionally distinct from the desktop ``Memory Extracted``
(proactive screen-context assistant) and from ``Memory Created`` (which is a
recording/conversation-session reconciliation proxy, not extracted memory).

**`CONVERSATION_MEMORIES_EXTRACTED`** = `'Conversation Memories Extracted'`

**`SOURCE_TRANSCRIPTION`** = `'transcription'`

**`SOURCE_EXTERNAL_INTEGRATION`** = `'external_integration'`

**`_VALID_SOURCES`** = `frozenset({SOURCE_TRANSCRIPTION, SOURCE_EXTERNAL_INTEGRATION})`

**`PATH_CANONICAL`** = `'canonical'`

**`PATH_LEGACY`** = `'legacy'`

**`_VALID_PATHS`** = `frozenset({PATH_CANONICAL, PATH_LEGACY})`


## class `ConversationMemoryExtractionResult`

Result of one transcript-conversation memory extraction pass.

Returned by the extraction paths and emitted once at the public
``extract_memories`` boundary. ``count == 0`` means nothing was persisted
(the path returned before any durable write) and no event is emitted;
``count > 0`` means persistence succeeded.

Decorators: `dataclass(frozen=True)`

- **`count`** = `int`
- **`source`** = `str`
- **`path`** = `str`

## Functions

### `source_for_conversation(conversation: Any) -> str`

Closed ``source`` dimension for an extraction, derived from the
conversation's source. External-integration text extraction is a distinct
input from transcript-segment extraction.

### `emit_conversation_memories_extracted(uid: str, conversation_id: str, result: ConversationMemoryExtractionResult, *, source_platform: str = 'unknown') -> None`

Attempt the event for one successful extraction, at most once per
``(uid, conversation_id)``. No-op when identity is empty, nothing was
persisted, or a prior pass already claimed the delivery attempt.

## Internal functions

### `_bucket_memory_count(count: int) -> str`

Closed memory-count bucket so the raw count never reaches PostHog.

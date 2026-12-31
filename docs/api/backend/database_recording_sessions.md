# `database.recording_sessions`

<small>`database/recording_sessions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/recording_sessions.py)</small>

Durable listen recording-session bindings and ordered lifecycle envelopes.

The user-scoped resource is the authority for mapping one recording session to
one conversation.  It intentionally stores only routing metadata: never
transcript text, credentials, or WebSocket payloads.  Conversation lifecycle
mutation remains owned by ``utils.conversations.lifecycle``; this adapter only
persists the recording identity and its outbound event sequence.

**`RECORDING_SESSIONS_COLLECTION`** = `'recording_sessions'`

**`CONVERSATIONS_COLLECTION`** = `'conversations'`

**`RECORDING_SESSION_SCHEMA_VERSION`** = `1`

**`LIFECYCLE_ENVELOPE_VERSION`** = `1`

**`RECORDING_SESSION_LEASE_DURATION`** = `timedelta(minutes=5)`

**`_TERMINAL_PHASES`** = `frozenset({'completed', 'failed', 'discarded'})`


## class `RecordingSessionBinding(TypedDict)`

- **`recording_session_id`** = `str`
- **`conversation_id`** = `str`
- **`lifecycle_version`** = `int`
- **`lifecycle_phase`** = `str`
- **`lifecycle_sequence`** = `int`
- **`mapping_conflict`** = `bool`

## class `RecordingSessionEvent(TypedDict)`

- **`recording_session_id`** = `str`
- **`conversation_id`** = `str`
- **`lifecycle_version`** = `int`
- **`lifecycle_phase`** = `str`
- **`lifecycle_sequence`** = `int`
- **`accepted`** = `bool`
- **`discard_reason`** = `str | None`

## Functions

### `create_or_get_recording_session(uid: str, recording_session_id: str, proposed_conversation_id: str, *, firestore_client: Any = None, include_conversation_snapshot: bool = False) -> dict[str, Any]`

Atomically bind a session to exactly one canonical conversation ID.

### `renew_recording_session_lease(uid: str, recording_session_id: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

Renew a live session's lease against its identity and phase fence.

### `get_recording_session(uid: str, recording_session_id: str, *, firestore_client: Any = None) -> RecordingSessionBinding | None`

Read the canonical binding without proposing or mutating an identity.

### `tombstone_and_delete_empty_conversation(uid: str, conversation_id: str, recording_session_id: str | None, *, firestore_client: Any = None, deleted_conversation: dict[str, Any] | None = None, recovery_cutoff: datetime | None = None, require_expired_recording_lease: bool = False, allow_empty_server_batch: bool = False, transaction_guard: Any = None) -> bool`

Atomically delete an empty live row and terminalize its bound session.

Segment/photo writes set the conversation's durable ``has_content`` marker
in transactions on this same parent document. Firestore therefore retries
this transaction when a late content write wins, preventing cleanup from
deleting user data based on a stale empty read.

``deleted_conversation``, when supplied, receives the raw snapshot this
transaction actually deleted. Physical cleanup that has to reason about the
row's contents must read them from here rather than fetching the document
itself: by the time this returns the row is gone, and a fetch beforehand
would decide against a snapshot a concurrent write can still invalidate.

### `record_lifecycle_event(uid: str, recording_session_id: str, conversation_id: str, phase: RecordingPhase, *, firestore_client: Any = None) -> RecordingSessionEvent`

Append a monotonic lifecycle envelope, rejecting stale or misbound events.

## Internal functions

### `_now() -> datetime`

### `_client(firestore_client: Any = None) -> Any`

### `_session_ref(client: Any, uid: str, recording_session_id: str) -> Any`

### `_binding(data: dict[str, Any], recording_session_id: str, *, mapping_conflict: bool) -> RecordingSessionBinding`

### `_create_or_get_recording_session_txn(transaction: Any, session_ref: Any, conversations_collection: Any, uid: str, recording_session_id: str, proposed_conversation_id: str, now: datetime, include_conversation_snapshot: bool) -> dict[str, Any]`

### `_renew_recording_session_lease_txn(transaction: Any, session_ref: Any, uid: str, recording_session_id: str, conversation_id: str, now: datetime) -> bool`

### `_record_lifecycle_event_txn(transaction: Any, session_ref: Any, recording_session_id: str, conversation_id: str, phase: RecordingPhase, now: datetime) -> RecordingSessionEvent`

# `database.chat`

<small>`database/chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat.py)</small>

**`CURRENT_CHAT_SESSION_SCAN_LIMIT`** = `200`

**`BATCH_LIMIT`** = `500`

**`FILES_BATCH_LIMIT`** = `499`

**`DELETE_MESSAGES_BATCH_LIMIT`** = `200`

**`DELETE_MESSAGES_CONFLICT_RETRIES`** = `3`

**`CHAT_MESSAGES_VISIBLE_PAGE_SCAN_SLACK`** = `1000`


## class `ClientMessageIdPayloadConflict(ValueError)`

The same client id was reused for a different immutable message.

## class `MessageReconcileCursorError(ValueError)`

A desktop journal cursor is absent or outside the authenticated scope.

## Functions

### `is_automatic_chat_message(message: Dict[str, Any]) -> bool`

Filter provenance, never rich block types or assistant-only text guesses.

### `typed_message_document(doc: Any) -> Dict[str, Any]`

Typed adapter for a Firestore DocumentSnapshot.to_dict() result.

Returns an empty dict when the document has no fields (None payload),
so callers can safely mutate and read keys without Optional checks.

### `decrypt_message_payload(message_data: Dict[str, Any], uid: str) -> Dict[str, Any]`

Public read-path decryption for one raw message document.

Callers outside this module (the feedback-report context hydrator) need the
same enhanced-protection handling `get_message` applies, but starting from a
raw snapshot dict they already hold. Exposed rather than reaching into the
private helper so the encryption contract has one owner.

### `add_message(uid: str, message_data: Dict[str, Any]) -> Dict[str, Any]`

`@set_data_protection_level(data_arg_name='message_data')` `@prepare_for_write(data_arg_name='message_data', prepare_func=_prepare_data_for_write)`

### `add_app_message(text: str, app_id: str, uid: str, conversation_id: Optional[str] = None, *, proactivity_item_id: Optional[str] = None) -> Message`

Add a chat message an app posted for the user, linking it to that app's chat session so it
appears in the chat feed. get_messages filters by chat_session_id whenever a session exists, so
a message stored without one is never returned on that path.

### `add_integration_chat_message(text: str, app_id: Optional[str], uid: str) -> Message`

Add a chat message from an external integration (e.g. notification API),
linking it to the user's existing chat session so it appears in the chat feed.

### `add_summary_message(text: str, uid: str) -> Message`

### `get_app_messages(uid: str, app_id: str, limit: int = 20, include_conversations: bool = False) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=_prepare_message_for_read)`

Return an app's newest visible messages, up to ``limit``.

``reported`` is intentionally filtered in Python because the legacy data
model permits the field to be absent.  The Firestore limit must therefore
not run before that visibility rule: a reported row inside the raw page
would otherwise consume a caller-visible slot and leave an older visible
message unfetched.  This follows the same bounded visible-row scan as
``get_messages`` below. Automatic rows do not consume its reported-row
budget: only collection exhaustion may end a page inside an automatic prefix.

### `get_messages(uid: str, limit: int = 20, offset: int = 0, include_conversations: bool = False, app_id: Optional[str] = None, chat_session_id: Optional[str] = None) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=_prepare_message_for_read)`

Return a visible chat page with offset counted only in visible rows.

Firestore cannot apply ``reported != True`` cheaply for legacy docs that omit
the field, so reported rows are filtered in Python. Applying ``limit`` /
``offset`` on the raw query first makes pages short and advances past
visible messages the client never saw. Scan with a bounded budget (same
spirit as ``get_messages_reconcile_page``) until ``offset`` visible rows are
skipped and ``limit`` visible rows are collected. Automatic rows do not
consume that budget; a finite automatic prefix cannot masquerade as EOF.

### `get_messages_reconcile_page(uid: str, *, limit: int, cursor_message_id: Optional[str] = None, app_id: Optional[str] = None, chat_session_id: Optional[str] = None) -> tuple[List[Dict[str, Any]], Optional[str], bool]`

`@prepare_for_read(decrypt_func=_prepare_message_for_read)`

Return a stable, owner-scoped keyset page for the desktop journal.

`get_messages` remains offset-compatible for existing clients. This path is
deliberately separate: a Firestore document snapshot cursor cannot skip or
duplicate rows when a newer message is inserted between page requests.
Reported rows are scanned but not returned, with a bounded scan budget and a
cursor over the last inspected document so filtering cannot stall progress.

### `get_message_count(uid: str) -> int`

Return the number of chat messages visible to the user.

Reported messages are hidden from every chat view (``get_messages`` and ``get_app_messages``
skip ``reported == True``), so this stat excludes them too; otherwise it would exceed the number
of messages the user can actually see anywhere. Uses count() aggregation (total minus the
reported subset) rather than streaming every message. A ``reported == False`` count would be
wrong because legacy messages may omit the field.

### `iter_all_messages(uid: str, batch_size: int = 1000) -> Iterator[Dict[str, Any]]`

Yield all chat messages for a user, decrypted, in batches. Used for streaming data export.

### `get_message(uid: str, message_id: str) -> tuple[Message, str] | None`

### `report_message(uid: str, msg_doc_id: str) -> Dict[str, str]`

### `update_message_rating(uid: str, message_id: str, rating: Optional[int]) -> Optional[Dict[str, Any]]`

Update the rating on a message document.

Returns the already-streamed message snapshot on success so analytics can
copy identifiers (notification kind, app_id) without a second Firestore read.
Returns None if the message does not exist.

### `batch_delete_messages(parent_doc_ref: Any, batch_size: int = 450, app_id: Optional[str] = None, chat_session_id: Optional[str] = None) -> None`

### `clear_chat(uid: str, app_id: Optional[str] = None, chat_session_id: Optional[str] = None) -> Optional[Dict[str, str]]`

### `add_multi_files(uid: str, files_data: List[Dict[str, Any]]) -> None`

### `get_chat_files(uid: str, files_id: Optional[List[str]] = None) -> List[Dict[str, Any]]`

### `get_chat_files_desc(uid: str, files_id: Optional[List[str]] = None, limit: int = 10) -> List[Dict[str, Any]]`

Get the most recent chat files ordered by created_at descending, optionally filtered by file IDs

### `delete_multi_files(uid: str, files_data: List[Dict[str, Any]]) -> None`

### `add_chat_session(uid: str, chat_session_data: Dict[str, Any]) -> Dict[str, Any]`

### `get_chat_session(uid: str, app_id: Optional[str] = None) -> Optional[Dict[str, Any]]`

The user's current chat session for an app.

Newest-first: an unordered `.limit(1)` lets Firestore return any matching
document, so once a user has more than one session for an app the "current"
one is whichever the index happens to yield. Callers treat this as the
session to read and append to, so an arbitrary pick silently splits a
conversation across sessions.

The ordering is applied after the read, not by `order_by`, because Firestore
drops documents that lack the ordered field entirely. `add_chat_session`
writes whatever dict it is handed, so a session with no `created_at` is
representable — and ordering in the query would make those sessions
invisible here, stranding a user's existing history behind a brand new
session. A session with no timestamp sorts oldest, and its id breaks ties so
the answer is stable across calls.

### `get_chat_session_by_id(uid: str, chat_session_id: str) -> Optional[Dict[str, Any]]`

Get a specific chat session by its ID

### `delete_chat_session(uid: str, chat_session_id: str, cascade_messages: bool = False) -> Optional[bool]`

### `add_message_to_chat_session(uid: str, chat_session_id: str, message_id: str) -> None`

### `add_files_to_chat_session(uid: str, chat_session_id: str, file_ids: List[str]) -> None`

### `get_chats_to_migrate(uid: str, target_level: str) -> List[Dict[str, Any]]`

Finds all chat messages that are not at the target protection level by fetching all documents
and filtering them in memory. This simplifies the code but may be less performant for
users with a very large number of documents.

### `migrate_chats_level_batch(uid: str, message_doc_ids: List[str], target_level: str) -> None`

Migrates a batch of chat messages to the target protection level.

### `create_chat_session(uid: str, title: Optional[str] = None, app_id: Optional[str] = None) -> Dict[str, Any]`

### `acquire_chat_session(uid: str, app_id: Optional[str] = None) -> str`

Get or create a chat session for the given app_id (None = main chat).

Queries by plugin_id to match both Python chat.py and Rust backend behavior.
For main chat (app_id=None), matches sessions where plugin_id is None.

### `get_chat_sessions(uid: str, app_id: Optional[str] = None, limit: int = 50, offset: int = 0, starred: Optional[bool] = None) -> List[Dict[str, Any]]`

### `update_chat_session(uid: str, session_id: str, title: Optional[str] = None, starred: Optional[bool] = None) -> Optional[Dict[str, Any]]`

### `save_message(uid: str, text: str, sender: str, app_id: Optional[str] = None, session_id: Optional[str] = None, metadata: Optional[str] = None, content_blocks: Optional[List[Dict[str, Any]]] = None, client_message_id: Optional[str] = None, message_source: str = 'desktop_chat', journal_revision: Optional[int] = None, *, firestore_client: Any = None) -> Dict[str, Any]`

Save a chat message for the desktop app.

Writes all fields expected by chat.py's Message model so messages are
visible across platforms.  Auto-acquires a session if none provided.

### `delete_messages(uid: str, app_id: Optional[str] = None, session_id: Optional[str] = None) -> int`

Delete messages and apply inverse session metadata updates atomically.

## Internal functions

### `_encrypt_chat_data(chat_data: Dict[str, Any], uid: str) -> Dict[str, Any]`

### `_decrypt_chat_data(chat_data: Dict[str, Any], uid: str) -> Dict[str, Any]`

### `_prepare_data_for_write(data: Dict[str, Any], uid: str, level: str) -> Dict[str, Any]`

### `_prepare_message_for_read(message_data: Dict[str, Any], uid: str) -> Dict[str, Any]`

### `_update_chat_session_if_exists(uid: str, chat_session_id: str, values: Dict[str, Any], what: str) -> bool`

Apply a derived-state update to a chat session, tolerating a deleted session.

The message/file id lists and the OpenAI ids are derived state the session
document owns. Every writer below runs after a multi-second LLM call, and
DELETE /v2/messages (clear chat) deletes the session it read at the start of
that same window — so a concurrent clear, or a client retrying the slow
request, leaves these writes pointing at a tombstone. Firestore's update()
then raises NotFound and the user's chat call 500s even though the work it
was reporting already succeeded. A session that no longer exists has nothing
to record.

Returns True when the update was applied.

### `_normalize_chat_session(data: Optional[dict]) -> Optional[dict]`

Guarantee a v2 chat-session dict satisfies ``ChatSessionResponse``.

Firestore holds sessions written by several code paths (Python v2, the Rust
desktop backend, legacy docs). Some rows are missing fields the response
model requires (``title``, ``created_at``, ``message_count``, ``starred``),
which makes FastAPI raise ``ResponseValidationError`` (HTTP 500). Fill safe
defaults so listing/reading sessions never 500 on an incomplete doc.

### `_apply_existing_message_revision(message_ref: Any, *, text: str, sender: str, app_id: Optional[str], session_id: Optional[str], metadata: Optional[str], content_blocks: Optional[List[Dict[str, Any]]], message_source: str, payload_hash: str, journal_revision: Optional[int], firestore_client: Any = None) -> Optional[Dict[str, Any]]`

Atomically arbitrate an idempotent retry or monotonic journal enrichment.

### `_assert_message_identity(existing: Dict[str, Any], *, sender: str, app_id: Optional[str], session_id: Optional[str], message_source: str) -> None`

### `_message_revision_response(msg_id: str, existing: Dict[str, Any], now: datetime) -> Dict[str, Any]`

### `_assert_idempotent_message_payload(existing: Dict[str, Any], *, text: str, sender: str, app_id: Optional[str], session_id: Optional[str], metadata: Optional[str], message_source: str, payload_hash: str, content_blocks: Optional[List[Dict[str, Any]]] = None) -> None`

Reject an idempotency-key collision without exposing message content.

### `_message_idempotency_payload_hash(*, text: str, sender: str, app_id: Optional[str], session_id: Optional[str], metadata: Optional[str], message_source: str, content_blocks: Optional[List[Dict[str, Any]]] = None) -> str`

Return a stable digest of the caller-controlled immutable payload.

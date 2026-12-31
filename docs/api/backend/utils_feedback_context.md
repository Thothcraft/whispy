# `utils.feedback_context`

<small>`utils/feedback_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/feedback_context.py)</small>

Resolve and hydrate the conversation context around a thumbs-down.

Two functions, deliberately split, because they run under different trust:

* ``resolve_chat_context`` runs in the nightly report job. It reads only the
  plaintext metadata on a message document — id, sender, created_at,
  chat_session_id — and never touches ``text``. That is enforced at the wire by
  a Firestore field mask (``_METADATA_FIELDS``), not merely by which keys this
  code happens to read: the encrypted body is never sent to the job at all. Its
  output is a pointer list that is safe to persist.

* ``hydrate_context`` runs on one admin request at a time, decrypts the turns
  the pointer names, and returns them to the caller without writing them
  anywhere. This is the only path where negative-feedback conversation text
  exists in plaintext, and it exists only for the life of the response.

Keeping them apart is what lets the daily report be materialized without
creating a second, unencrypted copy of user conversations.

**`FOLLOW_UP_WINDOW_SECONDS`** = `5 * 60`

**`MAX_PRECEDING_TURNS`** = `10`

**`MAX_FOLLOW_UP_TURNS`** = `10`

**`MAX_HYDRATED_TEXT_CHARS`** = `4000`

**`_METADATA_FIELDS`** = `['id', 'sender', 'created_at', 'chat_session_id']`


## Functions

### `resolve_chat_context(uid: str, message_id: str, *, chat_session_id: Optional[str] = None, follow_up_window_seconds: int = FOLLOW_UP_WINDOW_SECONDS) -> FeedbackContextPointer`

Build the pointer window around a rated chat message.

Before: turns in the same ``chat_session_id`` up to the rated one, newest
``MAX_PRECEDING_TURNS`` kept. After: every turn within the follow-up window,
*regardless of session*, because a user who gives up on a bad answer and
starts a fresh session is exactly the follow-up worth seeing.

Reads no message text.

### `resolve_context(uid: str, target_kind: FeedbackTargetKind, target_id: str, *, chat_session_id: Optional[str] = None) -> FeedbackContextPointer`

Dispatch by target kind.

Only chat messages have a turn-shaped neighbourhood. A rated conversation
summary or a discarded memory is a single artifact — the report links to it
by id and the reviewer opens it, rather than us inventing a fake transcript
around it.

### `hydrate_context(pointer: FeedbackContextPointer) -> FeedbackContextHydrated`

Decrypt the turns a pointer names. Response-scoped; never persisted.

## Internal functions

### `_typed_doc(doc: Any) -> Dict[str, Any]`

Typed adapter for a Firestore snapshot's `to_dict()` (SDK stub gap).

### `_as_utc(value: Any) -> Optional[datetime]`

Firestore returns DatetimeWithNanoseconds; normalize to aware UTC.

### `_messages_ref(uid: str)`

### `_select_metadata(query: Any) -> Any`

Apply the metadata projection, tolerating fakes that lack `select`.

### `_find_message(uid: str, message_id: str, *, metadata_only: bool) -> Optional[Tuple[str, Dict[str, Any]]]`

### `_turn(raw: Dict[str, Any], rated_at: datetime, position: str) -> Optional[FeedbackContextTurn]`

### `_readable_text(raw: Dict[str, Any], uid: str) -> Optional[str]`

Decrypt one message body, or None if it did not come back readable.

`utils.encryption.decrypt` returns its *input* when decryption fails — wrong
key, rotated secret, corrupt blob — and `_decrypt_chat_data` swallows the
error. So a failed decrypt is indistinguishable from a successful one by
exception alone: the caller gets base64 ciphertext typed as `str`. Comparing
against the stored value is what actually detects it, and only for
`enhanced` rows, where the stored value is known to be ciphertext.

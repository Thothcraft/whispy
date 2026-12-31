# `utils.conversations.typesense_index`

<small>`utils/conversations/typesense_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/typesense_index.py)</small>

First-party Typesense projection of the durable conversation store.

Prod conversation search (`utils.conversations.search`) reads the Typesense
``conversations`` collection. Writes to that collection historically came only
from the Firebase extension ``typesense/firestore-typesense-search`` (instance
``firestore-typesense-conversations``, Cloud Run
``ext-firestore-typesense-conversations-indexonwrite``), which is not part of
this monorepo. This module mirrors that pipe: every durable conversation
write/delete now dual-writes the same projection from the backend, the same
posture the memory keyword index (`utils.memory.atom_keyword_index`) already
has for memories.

Runbook: the Firebase extension is deliberately still installed and still
indexing. This code dual-writes on top of it — documents are keyed by
conversation id and upserted idempotently, so the two writers converge on the
same content. Do NOT uninstall or disable ``firestore-typesense-conversations``
here; removal is a follow-up ops step taken only after this first-party writer
has baked in prod and its coverage has been verified against the extension's
documents.

Field contract — must match what search already queries and what the extension
indexed: ``id, userId, created_at, started_at, finished_at, discarded,
structured, geolocation``. ``transcript_segments`` and per-segment speaker
fields are NOT part of the Typesense schema (Typesense rejects them with 400),
so the projection is a strict allow-list: fields not named above can never
reach Typesense through this module.

E2EE accounts are skipped the same way the atom keyword index skips them, and
a skip deletes any document previously indexed for that conversation so a
policy change cannot leave plaintext readable.

Everything here is fail-open: a Typesense or Firestore read error is logged,
counted, and swallowed. Search indexing must never fail a durable
conversation write.

No per-conversation revision CAS or sync mutex guards these writes: the
Firebase extension still owns production indexing and already races every
first-party write, and Typesense upserts are idempotent per document id.
Serialization is a follow-up for when the extension is removed.

**`CONVERSATION_TYPESENSE_COLLECTION`** = `'conversations'`

**`CONVERSATION_INDEX_WRITES_ENV`** = `'TYPESENSE_CONVERSATION_INDEX_WRITES'`

**`_DISABLED_VALUES`** = `frozenset({'0', 'false', 'off', 'no'})`

**`_INDEXED_FIRESTORE_FIELDS`** = `('id', 'structured', 'created_at', 'discarded', 'deleted', 'recording', 'dream_duplicate_of', 'started_at', 'finished_at`

**`CONVERSATION_TYPESENSE_INDEX_EVENTS`** = `Counter('omi_conversation_typesense_index_events_total', 'First-party conversation Typesense projection outcomes by boun`

**`_TRANSIENT_ERROR_MARKERS`** = `('timed out', 'timeout', 'connection refused', 'connection reset', 'temporarily unavailable', 'service unavailable')`


## Functions

### `typesense_configured() -> bool`

Return True when the shared Typesense env vars are present.

### `conversation_index_writes_enabled() -> bool`

Return whether first-party conversation index writes should run.

Default on whenever the shared Typesense env is configured (the same env
search already requires), so dual-write begins in every environment that
can already serve conversation search. ``TYPESENSE_CONVERSATION_INDEX_WRITES``
is an explicit kill switch for that default.

### `user_allows_conversation_index(uid: str, *, db_client: Any = None) -> bool`

Return whether the account may use the conversation keyword projection.

Indexing remains opt-out for E2EE accounts, matching the atom keyword index
posture. There is no UID entitlement/cohort branch.

### `build_conversation_index_document(uid: str, conversation_data: Dict[str, Any]) -> Optional[Dict[str, Any]]`

Build the Typesense document for one conversation, or None when unindexable.

Strict allow-list: only the fields the ``conversations`` collection schema
declares ever leave this function. ``transcript_segments``, speaker fields,
photos, and app results cannot be indexed because they are never read.

### `delete_conversation_index_doc(uid: str, conversation_id: str) -> bool`

Remove one conversation from the index; ObjectNotFound counts as done.

Deliberately not gated on the write flag or the user policy: deletes are
privacy hygiene and must keep flowing when dual-writes are disabled.

### `sync_conversation_index_after_write(uid: str, conversation_id: str, *, firestore_client: Any = None, db_client: Any = None) -> bool`

Converge the index to the durable state of one conversation after a write.

Fail-open by contract: this function never raises, so a Typesense outage
degrades search freshness, never the Firestore write that called it.

### `purge_user_conversation_index(uid: str, *, raise_on_failure: bool = False) -> int`

Delete every indexed conversation for a user. Returns the deleted count.

Used by the account-deletion wipe. Filter-based, so it stays executable
even after the Firestore user document is gone.

## Internal functions

### `_resolve_default_db_client() -> Any`

### `_resolve_firestore_client() -> Any`

### `_record_fallback_helper(component: str, *, from_mode: str, to_mode: str, reason: str) -> None`

### `_count(event: str) -> None`

### `_record_index_fallback(exc: BaseException) -> None`

Fail-open telemetry per the shared fallback contract (`.github/agent-docs/fallback-telemetry.md`).

### `_payload_or_empty(value: object) -> Dict[str, Any]`

### `_typesense_filter_literal(value: str) -> str`

### `_typesense_client() -> Any`

### `_is_object_not_found(exc: BaseException) -> bool`

### `_epoch_seconds(value: object) -> Optional[int]`

Coerce a stored timestamp to unix seconds; None when not derivable.

### `_geolocation_point(value: object) -> Optional[list[float]]`

Coerce a stored geolocation to the Typesense ``[lat, lng]`` shape.

### `_json_safe(value: object) -> Any`

Make a Firestore projection JSON-serializable for Typesense upserts.

``structured`` still carries ``DatetimeWithNanoseconds`` (a datetime
subclass) from ``snapshot.to_dict()``. The Typesense client json-encodes
the upsert body; an unsanitized datetime fail-opens the whole dual-write.

### `_fetch_index_projection(uid: str, conversation_id: str, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

Read only the indexed fields of one conversation document.

The extension re-synced the whole Firestore document on every write; this
is the bounded equivalent. Returns None when the document is gone, which
routes the caller to an index delete (write-after-delete self-healing).

### `_sync_conversation_index_after_write(uid: str, conversation_id: str, *, firestore_client: Any = None, db_client: Any = None) -> bool`

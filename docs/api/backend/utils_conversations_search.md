# `utils.conversations.search`

<small>`utils/conversations/search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/search.py)</small>

**`_EXACT_CONVERSATION_PATH_PREFIX`** = `'/conversations/'`

**`_OWNER_SCOPED_CONVERSATION_REFERENCE`** = `re.compile('conversation:([A-Za-z0-9][A-Za-z0-9._~-]{0,95})\\Z')`


## class `ConversationSearchUnavailableError(Exception)`

Raised when Typesense is unreachable or times out (transient upstream failure).

## class `_LazyCollections` *(internal)*

### `__getitem__(self, name: str) -> Any`

### `__getattr__(self, name: str) -> Any`

## class `_LazyTypesenseClient` *(internal)*

### `__init__(self) -> None`

### `__getattr__(self, name: str) -> Any`

## Functions

### `parse_exact_conversation_reference(query: str) -> Optional[str]`

Extract a conversation ID from an owner-scoped reference, UUID, or Omi share URL.

``conversation:<id>`` is the machine-readable reference emitted by conversation result cards.
Callers hydrate the returned ID beneath the authenticated user's conversation collection, so
the reference does not grant cross-owner access. Its restricted ID alphabet keeps evidence refs,
paths, and natural-language lookalikes out of the exact-lookup path.

Bare IDs and share URLs intentionally remain UUID-only for backwards compatibility. Anything
else remains a natural-language query so partial IDs and lookalike URLs cannot turn search into
document probing.

### `clamp_conversation_search_pagination(page: Optional[int], per_page: Optional[int]) -> tuple[int, int]`

Clamp the unbounded search request pagination at the shared search boundary.

### `parse_search_date_range(start_date: Optional[str], end_date: Optional[str]) -> tuple[Optional[int], Optional[int]]`

### `conversation_matches_date_range(conversation: Dict[str, Any], start_date: Optional[float] = None, end_date: Optional[float] = None) -> bool`

Apply the same ``created_at`` timestamp filters to an exact hydrated conversation.

### `conversation_matches_speaker(conversation: Dict[str, Any], speaker_id: Optional[str]) -> bool`

Whether a hydrated Firestore conversation has at least one segment from the requested speaker.

speaker_id == 'user' means the account owner (segment.is_user), any other value is a person id
(segment.person_id). Falsy speaker_id means "no speaker filter" and matches everything.

### `browse_conversations_by_speaker(conversations: Iterable[Dict[str, Any]], speaker_id: str, *, page: int, per_page: int, scan_cap: int = SPEAKER_BROWSE_SCAN_CAP, batch: int = SPEAKER_BROWSE_BATCH, include_discarded: bool = False, budget: Optional[ListReadBudget] = None, can_recover_locked: Optional[Callable[[Dict[str, Any]], bool]] = None) -> Dict[str, Any]`

Return one page of the newest conversations that contain ``speaker_id``.

``conversations`` is one newest-first iterator — production wires
``database.conversation_scan.iter_conversations``, which pages by snapshot
cursor under a ``ListReadBudget`` (never ``offset``), so invisible rows
advance the cursor and cannot end the scan early (#19908). Filtering the
first ``per_page`` rows (what the Typesense browse did) only finds a
speaker who appears in the very latest conversations; this keeps reading
until the requested page is full, ``scan_cap`` is hit, or the reader's
budget truncates the stream.

The iterator ends the scan when it runs out — a short pull is real
exhaustion. Locked matches are dropped unless a caller-owned recovery
policy admits them. That caller must persist recovery on the selected page
before returning content; skipped pages and lookahead need no writes.

### `search_conversations(uid: str, query: str, page: int = 1, per_page: int = 10, include_discarded: bool = True, start_date: Optional[int] = None, end_date: Optional[int] = None, speaker_id: Optional[str] = None, *, include_locked: bool = False) -> Dict[str, Any]`

### `keyword_search_conversation_ids(uid: str, query: str, limit: int = 5, start_date: Optional[int] = None, end_date: Optional[int] = None, *, page: int = 1, raise_on_error: bool = False) -> List[str]`

Typesense keyword search returning only conversation ids, for hybrid (keyword + vector) retrieval.

Fail-open by default; raise_on_error lets chat disclose keyword degradation.

### `merge_conversation_search_ids(keyword_ids: List[str], vector_ids: List[str]) -> List[str]`

Merge keyword and vector search results, keyword hits first (exact text matches), deduplicated.

## Internal functions

### `_canonical_conversation_uuid(value: str) -> Optional[str]`

Return a normalized UUID only when ``value`` is a complete canonical UUID.

### `_is_typesense_transient_error(exc: BaseException) -> bool`

### `_typesense_connection_timeout_seconds() -> int`

### `_get_typesense_client() -> Any`

### `_lazy_getattr(target: Any, name: str) -> Any`

### `_utc_iso(ts: int) -> str`

Convert a stored unix timestamp to a timezone-aware UTC ISO 8601 string (with a +00:00 offset).

Typesense stores created_at/started_at/finished_at as unix timestamps. Rendering them with
``datetime.utcfromtimestamp(ts).isoformat()`` produced a NAIVE string with no offset, so the chat
model and clients could read a UTC time as local time and show conversation times hours off
(issue #4643). Anchoring to UTC keeps the offset explicit so consumers interpret it correctly.

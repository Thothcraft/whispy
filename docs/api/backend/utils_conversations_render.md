# `utils.conversations.render`

<small>`utils/conversations/render.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/render.py)</small>

## Functions

### `resolve_display_tz(tz: Optional[str]) -> Any`

Return ``(tzinfo, label)`` for rendering timestamps in a user's local timezone.

Falls back to ``(UTC, "UTC")`` when the zone is missing or not a valid IANA name.
Shared by the chat retrieval tools so every user-facing timestamp is shown in the
user's local time rather than UTC (see issue #4643).

### `format_local_time(dt: datetime, display_tz: tzinfo, tz_label: str) -> str`

Render a stored timestamp as a labelled wall clock in the user's timezone.

Every timestamp a chat tool hands the model must carry a timezone label. An unlabelled
UTC wall clock reads as local time to the model, which then states the wrong time of day
("tonight" for a mid-afternoon due date) — issues #4643 and #6214.

### `format_local_date(dt: datetime, display_tz: tzinfo) -> str`

Render a stored timestamp as a calendar date in the user's timezone.

Needed because the UTC date rolls over at a different instant than the user's: a memory
captured at 21:00 in Sao Paulo is stored as the next UTC day, so a raw UTC date is a day
late for anyone west of Greenwich in the evening (issue #6214).

### `populate_speaker_names(uid: str, conversations: List[Dict[str, Any]], *, preserve_api_values: bool = False) -> None`

Add speaker_name to transcript segments based on person_id mappings.

Mutates conversation dicts in-place. Works with both single conversations
(pass as [conv]) and lists.

### `populate_folder_names(uid: str, conversations: List[Dict[str, Any]]) -> None`

Add folder_name to conversations based on folder_id mappings.

Mutates conversation dicts in-place. Batch-loads all folder IDs in one query.

### `present_generated_note_sections(conversation: dict[str, Any]) -> dict[str, Any]`

Clean stored V3 note citations for detail reads without updating the record.

### `redact_legacy_live_recap_sections(conv: Dict[str, Any]) -> None`

Hide verifiably generated legacy LIVE sections without changing its owner-editable overview.

### `redact_conversation_for_list(conv: Dict[str, Any]) -> Dict[str, Any]`

Standard list-view redaction: strip detail fields, keep title/overview.

### `redact_conversation_for_integration(conv: Dict[str, Any]) -> Dict[str, Any]`

Integration-view redaction: strip private metadata and every projection.

This sink is a denylist plus a pinned ``Conversation`` field set, not an
explicit projection-free shape. The integration payload is a full
``Conversation.model_dump()`` (via ``conversation_to_dict``) with every
name in ``PROJECTION_FAMILY_FIELDS`` then removed. Installed third-party
apps consume this public contract; converting it to an allowlist would
drop fields they already read. Removal (``pop``), not null assignment:
setting the key to ``None`` would add a field that was never part of the
contract. Classifying a sibling on ``Conversation`` into
``PROJECTION_FAMILY_FIELDS`` is what strips it here; the trust-boundary
suite then requires every other denylist sink to clear it too. Locked
conversations also blank title/overview and drop evidence.

### `redact_conversations_for_list(conversations: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Apply standard list redaction to a batch of conversations.

### `redact_conversations_for_integration(conversations: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Apply integration redaction to a batch of conversations.

### `conversations_to_string(conversations: Sequence[Conversation], use_transcript: bool = False, include_timestamps: bool = False, people: Optional[List[Person]] = None, user_name: Optional[str] = None, tz: Optional[str] = None, clock: Optional[DisplayClock] = None, include_refs: bool = False, index_start: int = 1, truncation_notes: Optional[Dict[str, str]] = None, include_legends: bool = True) -> str`

Format a sequence of Conversation objects into a human-readable string.

Callers must pass deserialized Conversation objects (use factory.deserialize_conversation
for raw dicts). This function does NOT accept dicts.

When ``tz`` (an IANA timezone name like "America/Sao_Paulo") is provided, timestamps are
rendered in that timezone and labelled accordingly; otherwise they default to UTC. Pass the
user's timezone when this text is fed to the chat LLM so it reasons about times correctly.

### `serialize_datetimes(obj: Any) -> Any`

Recursively convert datetime objects to ISO format strings.

### `conversation_to_dict(conversation: Conversation) -> Dict[str, Any]`

Convert a Conversation to a JSON-safe dict with ISO datetime strings.

### `conversation_to_citation_card(conversation: Any) -> Dict[str, Any]`

Projection-free citation shape for chat RAG cards.

Explicit allowlist: never ``model_dump()`` of the Conversation. The
untrusted client projection is a sibling of ``structured`` and cannot
appear here. ``structured`` values are the server-authored canonical
fields, not the projection.

## Internal functions

### `_omit_list_note_claims(conv: Dict[str, Any]) -> Dict[str, Any]`

### `_strip_match_scores(conv: Dict[str, Any]) -> Dict[str, Any]`

Voice calibration evidence stays inside backend persistence and processing.

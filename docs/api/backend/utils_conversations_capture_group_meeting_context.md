# `utils.conversations.capture_group_meeting_context`

<small>`utils/conversations/capture_group_meeting_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/capture_group_meeting_context.py)</small>

Meeting identity carried by a capture group's members (#3244).

The shared-speech capture group confirms that its members recorded one event.
Clients render the primary row only, and the primary is the longest window —
often the pendant, whose own capture carries no meeting identity. When a
desktop meeting member holds ``external_data.calendar_meeting_context``
(participants, title) or approved screen frames, that identity describes the
event the user will read, so the primary's notes must see it.

Two seams consume this module:

- summarization-time context resolution (``_enrich_meeting_context``) merges
  member contexts through the ``member_contexts`` layer of
  ``resolve_meeting_context``;
- ``utils.conversations.capture_group_notes_refresh`` regenerates the primary's
  notes once per group revision when grouping delivered meeting context after
  the primary was already summarized.

Everything here is bounded and best effort: no member read may fail the
conversation being processed, and grouping itself stays metadata-only.

**`KILL_SWITCH_ENV`** = `'CAPTURE_GROUP_PRIMARY_NOTES_REFRESH_ENABLED'`

**`NOTES_REVISION_FIELD`** = `'capture_group_notes_revision'`

**`MEMBER_CONTEXT_FIELD`** = `'capture_group_member_context'`

**`_OFF_VALUES`** = `frozenset({'0', 'false', 'off', 'no'})`

**`_SHARED_SPEECH_METHODS`** = `frozenset({'overlap_shared_speech_v1', 'shared_speech'})`

**`_SHAREABLE_VISIBILITIES`** = `frozenset({'shared', 'public'})`


## class `PrimaryNotesGap`

A new evidence-bearing member can improve the primary's notes.

Decorators: `dataclass(frozen=True)`

- **`group_id`** = `str`
- **`revision`** = `int`
- **`primary_id`** = `str`
- **`member_context`** = `Optional[CalendarMeetingContext]`

## Functions

### `capture_group_primary_notes_enabled() -> bool`

On unless explicitly turned off (kill switch; repository norm).

### `dispatch_primary_notes_refresh(uid: str, conversation: Any) -> None`

Offer a just-finalized row to the primary notes refresh, sync/REST path.

``utils.conversations.capture_group_notes_refresh`` imports
``process_conversation``, so this dispatch loads it lazily exactly like
``meeting_notes_wiring``'s ``meeting_context_sources`` seam. Best effort:
never raises into the caller.

### `group_members(conversation: Any) -> list[dict[str, Any]]`

``[{'id', 'source'}, ...]`` for the conversation's capture-group members.

### `capture_group_record(conversation: Any) -> Any`

### `is_shared_speech_group(conversation: Any) -> bool`

Fail closed unless every member carries accepted shared-speech evidence.

### `shared_speech_group_record(uid: str, conversation: Any, *, firestore_client: Any = None) -> Optional[Any]`

Return current raw group provenance, loading it when the client model omits it.

### `member_row_is_shareable(row: Optional[Mapping[str, Any]]) -> bool`

Only already-shareable captures may contribute identity to a group note.

### `member_context_rows(uid: str, conversation: Any, *, group_record: Any = None, firestore_client: Any = None) -> dict[str, Mapping[str, Any]]`

Raw rows of the *other* group members, bounded by the group cap.

Field-projected snapshots: only the identity-relevant fields are read, so
member transcripts are never decrypted here.

### `merged_member_contexts(uid: str, conversation: Any, *, member_rows: Optional[Mapping[str, Mapping[str, Any]]] = None, firestore_client: Any = None) -> Optional[CalendarMeetingContext]`

The members' stored meeting contexts merged in record order, or None.

### `primary_notes_gap(primary_row: Mapping[str, Any], member_rows: Mapping[str, Mapping[str, Any]], *, has_new_meeting_evidence: bool = False) -> Optional[PrimaryNotesGap]`

Return a refresh only for new evidence in an eligible shared-speech group.

## Internal functions

### `_value(value: Any, name: str) -> Any`

### `_context_from_row(row: Optional[Mapping[str, Any]]) -> Optional[CalendarMeetingContext]`

# `utils.conversations.meeting_context_pack`

<small>`utils/conversations/meeting_context_pack.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_context_pack.py)</small>

Bounded background context pack for rich meeting notes.

Gathers prior-meeting gists, people facts, goals, memories, and (flag-gated)
screen text for the notes-v2 dynamic block. Every read is individually
best-effort: a failing source degrades to absent context and never blocks note
generation. Pure types/rendering live in ``meeting_context_render``; only ``gather_*`` does I/O.

**`MAX_PRIOR_MEETINGS`** = `3`

**`MAX_PRIOR_OPEN_ITEMS`** = `3`

**`MAX_PRIOR_GIST_CHARACTERS`** = `300`

**`PRIOR_MEETING_LOOKBACK_DAYS`** = `180`

**`MAX_PEOPLE_DOCS`** = `100`

**`MAX_SCREEN_ROWS`** = `80`


## Functions

### `resolve_owner_identity(uid: str) -> tuple[Optional[str], tuple[str, ...]]`

Best-effort owner display name and known email addresses.

Reads the existing auth helper plus one user profile document; collects
whichever string/list email fields actually exist. Both reads are cheap and
individually guarded — an outage yields (None, ()) rather than a failure.

### `load_people_documents(uid: str) -> list[dict[str, Any]]`

One bounded read of the user's people catalog, shared by roster and pack.

### `gather_prior_meetings(uid: str, conversation: Any, roster: MeetingRoster, started_at: Optional[datetime], timezone_name: Optional[str]) -> tuple[PriorMeetingNote, ...]`

Public, best-effort form of the prior-meeting source (same series or participants).

### `gather_meeting_context_pack(uid: str, conversation: Any, roster: MeetingRoster, *, people: Optional[Sequence[Mapping[str, Any]]] = None, include_screen_text: bool = False, timezone_name: Optional[str] = None, screen_moments: Sequence[str] = (), preserve_screen_rows: bool = False) -> Optional[MeetingContextPack]`

Assemble the background pack. Every source degrades independently.

``people`` lets the caller reuse the single bounded people-catalog read it
already made for roster normalization; when omitted the read happens here.
Returns None when no source produced anything — the dynamic block is then
simply absent.

## Internal functions

### `_log_source_failure(source: str, uid: str, exc: Exception) -> None`

### `_roster_identity(roster: MeetingRoster) -> tuple[set[str], set[str], set[str]]`

### `_participant_identity(raw_participants: Any) -> tuple[set[str], set[str], set[str]]`

### `_context_participants_overlap(context_data: Any, names: set[str], emails: set[str], person_ids: set[str]) -> bool`

### `_meeting_record_matches(record: Mapping[str, Any], names: set[str], emails: set[str], person_ids: set[str]) -> bool`

### `_record_person_ids(record: Mapping[str, Any]) -> set[str]`

### `_as_utc(value: Any) -> Optional[datetime]`

### `_local_date_label(value: Optional[datetime], timezone_name: Optional[str]) -> str`

### `_conversation_gist(conversation_data: Mapping[str, Any]) -> str`

### `_gather_prior_meetings(uid: str, conversation: Any, roster: MeetingRoster, started_at: Optional[datetime], timezone_name: Optional[str]) -> tuple[PriorMeetingNote, ...]`

### `_person_email_values(person: Mapping[str, Any]) -> set[str]`

Collect email-shaped strings from whichever email fields the doc carries.

### `_gather_people_facts(roster: MeetingRoster, people: Sequence[Mapping[str, Any]]) -> tuple[PersonFact, ...]`

### `_gather_goals(uid: str) -> tuple[str, ...]`

### `_gather_memories(uid: str, roster: MeetingRoster) -> tuple[str, ...]`

### `_gather_screen_rows(uid: str, conversation: Any) -> tuple[Mapping[str, Any], ...]`

### `_gather_screen_text(uid: str, conversation: Any) -> str`

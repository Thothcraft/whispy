# `utils.conversations.meeting_notes_wiring`

<small>`utils/conversations/meeting_notes_wiring.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_notes_wiring.py)</small>

Rich meeting-notes inputs shared by the notes, memory, and app prompts.

The notes path gathers the background context pack; the memory and app prompts
share only the normalized roster. Everything here is best effort — every read
degrades to absent context and a failure logs only the exception class, never
payloads that could carry participant data. This module must never import
``process_conversation``; callers bring their conversation and calendar context.

## Functions

### `meeting_context_sources() -> Any`

The rich retrieval backend is optional; hot imports stay cheap until used.

### `rich_roster_inputs(uid: str, conversation: Any, calendar_context: Optional[CalendarMeetingContext]) -> Tuple[Optional[MeetingRoster], bool]`

Roster + desktop-capture flag for the memory/app shared prefixes.

Never gathers the background pack. ``None`` roster means not meeting-like;
an empty roster means the composition failed and the strict rich path must
still hold.

### `rich_notes_inputs(uid: str, conversation: Any, calendar_context: Optional[CalendarMeetingContext], tz_str: str, *, include_background: bool, include_screen_text: bool) -> Tuple[Optional[MeetingRoster], Optional[str], bool, Tuple[NotesFrameImage, ...], int]`

Roster, optional rendered BACKGROUND CONTEXT block, desktop flag, frame
images for notes, and the approved-frame count.

The count is the screen-volume signal the notes tier gate escalates on; the
images are capped far below it (``MAX_NOTES_FRAME_IMAGES``), so they alone
can never say how screen-heavy the meeting was.

### `confirmed_corrections_context(conversation)`

### `notes_capture_sources(conversation: Any) -> list[str]`

Capture surfaces that recorded this event (one entry per capture-group member).

### `notes_agent_inputs(conversation: Any, desktop_capture: bool) -> Dict[str, Any]`

Extra notes-call inputs the agentic writer budgets on: window end and capture evidence.

## Internal functions

### `_screen_frame_evidence(uid: str, conversation: Any) -> Tuple[ScreenFrameEvidence, ...]`

### `_rich_meeting_roster(uid: str, conversation: Any, calendar_context: Optional[CalendarMeetingContext]) -> Tuple[Optional[MeetingRoster], List[Dict[str, Any]], bool, Tuple[ScreenFrameEvidence, ...]]`

Best-effort normalized roster plus the people-catalog read used for it.

The roster exists whenever this is meeting-like — resolved meeting context,
a desktop meeting-role capture, or the multi-party-speech gate — which is
also the condition under which the background pack may be gathered. Every
read inside degrades to absent context; nothing here may block note
generation. Returns ``(roster, people_docs, desktop_meeting_capture,
frame_evidence)`` so the notes path can reuse the people and frame reads
and every shared-prefix caller can pass the desktop flag through.

Approved frames remain notes evidence; their tile names never alter the roster.

### `_rich_meeting_context_block(uid: str, conversation: Any, roster: MeetingRoster, people_docs: List[Dict[str, Any]], tz_str: str, *, include_screen_text: bool, screen_moments: Tuple[str, ...] = ()) -> Optional[str]`

Render the BACKGROUND CONTEXT block for the notes prompt; None when the
pack comes back empty. Called only at the notes call site — memory and app
prompts share the roster but never gather background.

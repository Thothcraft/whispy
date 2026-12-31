# `utils.conversations.screen_frame_evidence`

<small>`utils/conversations/screen_frame_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/screen_frame_evidence.py)</small>

Approved meeting screenshots as evidence for the notes call.

The screen-frame judge already reads every candidate frame; for approved frames
it also records the participant names shown on call tiles and a short factual
summary of what was on screen. This module turns those stored fields (and, when
enabled, the frame pixels themselves) into notes inputs:

- roster names: tile names join the meeting context as ``screen_activity``
  participants when no better source already named them;
- SCREEN MOMENTS: time-offset summaries for the background context pack;
- images: up to four downscaled approved frames attached to the notes call.

Every read is best effort and bounded. Only this environment's frames are used
(`utils/screen_frames/environment.py`): dev and prod share Firestore, not buckets.
Rejected frames were never persisted, so they contribute nothing.

**`MAX_NOTES_FRAME_IMAGES`** = `4`

**`NOTES_FRAME_LONG_EDGE_PX`** = `1024`

**`NOTES_FRAME_JPEG_QUALITY`** = `80`

**`FRAME_READ_TIMEOUT_SECONDS`** = `3.0`

**`FRAME_READ_BUDGET_SECONDS`** = `6.0`

**`MAX_SCREEN_MOMENTS`** = `7`

**`MAX_SCREEN_FRAME_NAMES`** = `8`

**`MAX_GROUP_MEMBER_FRAME_READS`** = `3`

**`_NAME_DECORATION`** = `re.compile('\\s*(?:\\(.*?\\)|\\d{1,2}:\\d{2}\\s*(?:AM|PM)?|·.*)\\s*$', re.IGNORECASE)`

**`_NOT_A_NAME`** = `{'you', 'me', 'guest', 'host', 'presenting', 'participants', 'everyone'}`


## class `ScreenFrameEvidence`

Decorators: `dataclass(frozen=True)`

- **`frame_id`** = `str`
- **`captured_at`** = `datetime`
- **`role`** = `str`
- **`banner_suitability`** = `float`
- **`names`** = `tuple[str, ...]`
- **`summary`** = `str`
- **`conversation_id`** = `Optional[str]`

## Functions

### `load_screen_frame_evidence(uid: str, conversation_id: Optional[str]) -> tuple[ScreenFrameEvidence, ...]`

This environment's approved frames for the conversation, oldest first.

Nothing when the account's screenshot setting is off: hidden frames stay out
of every surface, notes and reprocessing included (contract §9).

### `load_capture_group_frame_evidence(uid: str, conversation: Any) -> tuple[ScreenFrameEvidence, ...]`

This conversation's approved frames plus its capture-group desktop members'.

The user reads the primary row, but a meeting's screen frames were captured
under the desktop members' conversation ids (a split meeting stores one set
per half). Member frames join oldest-first with the conversation's own, so
roster names, screen moments and frame images all reflect the whole event.
Non-desktop members hold no meeting frames and are not queried.

### `screen_frame_agent_names(evidence: Sequence[ScreenFrameEvidence]) -> list[str]`

AI-agent tiles on approved frames. They join the roster as agents (never
people) so the speaker-binding guard still sees them.

### `screen_frame_names(evidence: Sequence[ScreenFrameEvidence]) -> list[str]`

Human tile names the judge read off approved frames, most frequent first.

### `with_screen_frame_participants(context: Optional[CalendarMeetingContext], names: Sequence[str], *, started_at: Optional[datetime], duration_minutes: int) -> Optional[CalendarMeetingContext]`

Add frame-derived names that no better source already supplied.

A name already on the roster (same name, or same first and last token) is
skipped. A nameless email participant whose local part matches the name is
given that name instead of gaining a duplicate. Otherwise the name joins as
a new participant; with no context at all, a ``screen_activity`` context is
created for it.

### `screen_moment_lines(evidence: Sequence[ScreenFrameEvidence], started_at: Optional[datetime]) -> tuple[str, ...]`

``- [+mm:ss] summary (on screen: names)`` per approved frame with content.

### `load_notes_frame_images(uid: str, conversation_id: Optional[str], evidence: Sequence[ScreenFrameEvidence], started_at: Optional[datetime]) -> tuple[NotesFrameImage, ...]`

Up to four approved frames as JPEG data URLs, within a total read budget.

A frame that cannot be read in time is skipped; the notes call proceeds with
whatever loaded, or with none.

### `frame_evidence_started_at(conversation: Any) -> Optional[datetime]`

### `frame_evidence_duration_minutes(conversation: Any) -> int`

## Internal functions

### `_as_utc(value: Any) -> Optional[datetime]`

### `_clean_name(raw: str, *, agents: bool = False) -> Optional[str]`

A human tile name, or with ``agents`` an AI-agent tile the roster also classifies as one.

### `_frame_names(evidence: Sequence[ScreenFrameEvidence], *, agents: bool) -> list[str]`

### `_email_spells_name(email: str, name_tokens: Sequence[str]) -> bool`

Both the first and the last name token appear in the local part ("jordan.rivera").

A shared first name alone ("john.smith" vs a "John Doe" tile) is a different person.

### `_tokens(value: str) -> set[str]`

### `_offset_label(captured_at: datetime, started_at: Optional[datetime]) -> str`

### `_select_for_images(evidence: Sequence[ScreenFrameEvidence]) -> list[ScreenFrameEvidence]`

The banner (the judge's best recall frame) plus evenly spaced others, in capture order.

### `_downscale_jpeg(raw: bytes) -> bytes`

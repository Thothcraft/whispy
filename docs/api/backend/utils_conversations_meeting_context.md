# `utils.conversations.meeting_context`

<small>`utils/conversations/meeting_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_context.py)</small>

Bounded, read-only meeting context enrichment before note generation.

**`_MEETING_CONTEXT_FIELD_MODELS`** = `(CreateConversation, ExternalIntegrationCreateConversation)`

**`MAX_SCREEN_CONTEXT_ROWS`** = `80`

**`MAX_SCREEN_CONTEXT_CHARACTERS`** = `12000`

**`MIN_OVERLAP_SECONDS`** = `10`

**`MIN_OVERLAP_PERCENTAGE`** = `0.5`

**`MEETING_SEARCH_TOLERANCE_MINUTES`** = `30`

**`_CONFERENCING_MARKERS`** = `('zoom', 'microsoft teams', 'webex', 'facetime', 'google meet', 'meet.google')`

**`_CONFERENCING_URL_MARKERS`** = `('meet.google.com/', 'zoom.us/j/', 'teams.microsoft.com/l/meetup', 'webex.com/meet')`

**`_MESSAGING_CALL_APPS`** = `('telegram', 'discord', 'slack', 'whatsapp')`

**`_CALL_CONTROL_MARKERS`** = `('mute', 'unmute', 'end call', 'hang up', 'leave call', 'stop video', 'start video', 'screen share', 'screenshare', 'in `

**`_CALL_CONTROL_PATTERN`** = `re.compile('(?<!\\w)(?:' + '|'.join((re.escape(marker) for marker in _CALL_CONTROL_MARKERS)) + ')(?!\\w)')`

**`_MEET_TAB_TITLE`** = `re.compile('^meet\\s*[-\\u2013\\u2014]\\s*\\S', re.IGNORECASE)`

**`_MEET_CODE_TITLE`** = `re.compile('^meet\\s*[-\\u2013]\\s*[a-z]{3}-[a-z]{4}-[a-z]{3}\\b')`

**`_OCR_UI_WORDS`** = `{'audio', 'camera', 'chat', 'leave', 'meeting', 'microphone', 'more', 'mute', 'participants', 'reactions', 'record', 'sc`

**`_EMAIL_PATTERN`** = `re.compile('[A-Za-z0-9._%+\\-]+@[A-Za-z0-9.\\-]+\\.[A-Za-z]{2,}')`

**`_ROSTER_PATTERNS`** = `(re.compile('^(?P<people>.+?)\\s+(?:are|is)\\s+in\\s+this\\s+call\\b', re.IGNORECASE), re.compile('^(?P<people>.+?)\\s+(`

**`_NAME_DECORATION`** = `re.compile('\\s*(?:\\(.*?\\)|\\d{1,2}:\\d{2}\\s*(?:AM|PM)?|·.*)\\s*$', re.IGNORECASE)`

**`_NON_PERSON_WORDS`** = `{'account', 'admin', 'all', 'anyone', 'call', 'everyone', 'guest', 'guests', 'host', 'me', 'others', 'participants', 'pe`

**`_JOINER_WORDS`** = `{'and', 'with', 'vs', 'versus', 'or', 'et'}`

**`_TILE_GLYPH_PREFIX`** = `re.compile('^(?:[wW]?[Il]{1,4})(?=[A-Z][a-z])')`

**`MIN_TILE_ROWS`** = `3`

**`MIN_TILE_ROW_SHARE`** = `0.25`

**`MAX_TILE_NAMES`** = `8`

**`MIN_NON_CALL_ROWS_FOR_CHROME_CHECK`** = `3`

**`MAX_NON_CALL_ROW_SHARE`** = `0.5`

**`_TILE_PARTICLES`** = `{'al', 'bin', 'da', 'de', 'del', 'der', 'di', 'du', 'la', 'le', 'van', 'von'}`

**`_OWNER_TILE_MARKER`** = `re.compile('\\((?:[^)]*[,\\s])?you(?:[,\\s][^)]*)?\\)\\s*$', re.IGNORECASE)`

**`_MEET_CODE`** = `re.compile('\\b[a-z]{3}-[a-z]{4}-[a-z]{3}\\b', re.IGNORECASE)`

**`_TITLE_SEPARATORS`** = `re.compile('\\s[-–—|:]\\s')`

**`_TILE_CHROME_WORDS`** = `frozenset('access account accounts activities admin advisories agenda allow analytics api backgrounds bank banking billi`

**`_AI_AGENT_TILE_WORDS`** = `frozenset('agent ai assistant boardy bot chatbot companion fathom fireflies gemini granola meetbot notebot notes notetak`

**`_NATIVE_VIDEO_APPS`** = `('zoom', 'microsoft teams', 'webex', 'facetime')`

**`_CALL_WINDOW_TITLE`** = `re.compile('(?<!\\w)(?:zoom meeting|meeting|call|webinar|huddle)(?!\\w)')`

**`_UNREAD_TITLE_PREFIX`** = `re.compile('^\\(\\d+\\)\\s*')`

**`_TITLE_TRAILING_NOISE`** = `re.compile('[^\\w)]+$')`


## Functions

### `is_conferencing_row(row: dict[str, Any]) -> bool`

### `strip_leading_tile_glyphs(line: str) -> str`

Drop a speaking-indicator glyph OCR prefix glued to a tile-name line.

### `is_ai_agent_tile_name(name: str) -> bool`

### `latest_call_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]`

Latest call window, bounded to five minutes of sightings.

Production rows are chronological. Sort timestamped rows as callers may
supply a reversed page. Untimed fixtures retain their supplied order.
A different call title/app starts a new interval; old calls never vote.

### `call_tile_names(rows: list[dict[str, Any]], *, owner_names: Iterable[str] = (), owner_emails: Iterable[str] = (), current_only: bool = False) -> list[str]`

Human names shown as call-tile labels (see _call_tile_labels).

### `call_tile_agent_names(rows: list[dict[str, Any]], *, owner_names: Iterable[str] = (), owner_emails: Iterable[str] = (), current_only: bool = False) -> list[str]`

AI-agent tiles that pass the same persistence rule.

They are kept (as agents, never people) because an agent on the call is a
possible identity for a speaker cluster; dropping it would let the roster
bind a mixed remote channel to the one visible human. Only names the roster
classifier also recognises as agents are returned, so none becomes a human.

### `participants_from_ocr(texts: Iterable[str], *, tile_names: Iterable[str] = ()) -> list[MeetingParticipant]`

Identity from conferencing OCR, precision first.

A name is accepted only from a source that actually asserts participation:
  1. a roster sentence ("X and Y are in this call", "Meet with X"),
  2. a line whose first token matches the local part of an email address seen
     in the same window (so "Boardy Boardman" is corroborated by
     "boardy@boardy.ai", while "Coinflow Portal" has nothing behind it), or
  3. a persistent call-tile label, supplied by ``call_tile_names``.

Every other line is discarded, including lines that look exactly like names.
An empty list is the correct answer when nothing is corroborated: injecting
phantom participants corrupts attribution far more than absent context does.

### `context_from_screen_activity(rows: list[dict[str, Any]], *, started_at: datetime, finished_at: datetime, duration_seconds: Optional[float] = None, owner_names: Iterable[str] = (), owner_emails: Iterable[str] = ()) -> Optional[CalendarMeetingContext]`

Extract corroborated participants and a title from conferencing rows.

This deliberately avoids another LLM call. OCR is used only as metadata; the
transcript remains the authority for note claims. Returns None when no
participant can be corroborated — a title-only context adds nothing to the
prompt while implying an identity match that was not made. Call-tile
persistence is judged over every row, not the character-budgeted selection:
three full-desktop frames exhaust that budget.

### `context_from_calendar_link(link: CalendarEventLink) -> CalendarMeetingContext`

### `merge_meeting_contexts(primary: Optional[CalendarMeetingContext], fallback: Optional[CalendarMeetingContext]) -> Optional[CalendarMeetingContext]`

### `stored_meeting_window(record: dict[str, Any]) -> Optional[tuple[datetime, datetime]]`

The (start, end) of a stored meeting record, in UTC.

`end_time` is written by `POST /v1/calendar/meetings`, but older records and
records round-tripped through `CalendarMeetingContext` only carry
`duration_minutes`, so derive the end when it is absent.

### `select_overlapping_meeting(records: list[dict[str, Any]], *, started_at: datetime, finished_at: datetime) -> Optional[CalendarMeetingContext]`

Pick the stored meeting that best overlaps the conversation window.

Mirrors the Google-Calendar auto-link thresholds: an overlap must be at least
MIN_OVERLAP_SECONDS long *and* cover MIN_OVERLAP_PERCENTAGE of either the
meeting or the conversation, so a short recording cannot latch onto an
all-day block. Calendar-backed records outrank screen-derived records, then
ties break on longest overlap. Returns None when nothing qualifies — the
caller degrades to the next source.

### `resolve_meeting_context(*, direct: Optional[CalendarMeetingContext], stored: Optional[Callable[[], Optional[CalendarMeetingContext]]] = None, member_contexts: Optional[Callable[[], Optional[CalendarMeetingContext]]] = None, calendar: Optional[Callable[[], Optional[CalendarMeetingContext]]] = None, screen: Optional[Callable[[], Optional[CalendarMeetingContext]]] = None, on_error: Optional[Callable[[str, Exception], None]] = None) -> Optional[CalendarMeetingContext]`

Layer identity sources, best first, degrading to None.

`direct` is the context already on the conversation (sent by the client on the
create request). The suppliers are called in order and each is optional; a
supplier that is None is a disabled layer, and a supplier that raises is
reported via `on_error` and skipped. `member_contexts` supplies the merged
context carried by this capture's confirmed same-event group members: it
ranks below the conversation's own stored/direct context (which describe
this capture) and above a fresh calendar-overlap read, because shared speech
proved the members observed the same event. A better source always wins the
scalar fields; weaker sources only contribute participants the better ones
missed.

Returning None is a normal outcome, not a failure: summarization proceeds
without a CALENDAR MEETING CONTEXT block.

### `stored_meeting_context(conversation: Any) -> Optional[CalendarMeetingContext]`

### `store_meeting_context(conversation: Any, context: CalendarMeetingContext) -> None`

Attach a resolved meeting context to the conversation being processed.

Create models carry it as a field, the same way the client create path does;
a persisted ``Conversation`` carries it in
``external_data['calendar_meeting_context']``. Never raises: a model that can
carry the context neither way is left untouched, because losing the context
is always better than failing the conversation that carries it.

### `meeting_context_from_redis_mapping(uid: str, conversation: Any) -> Optional[CalendarMeetingContext]`

Exact conversation->meeting association, when one was recorded.

`redis_db.set_conversation_meeting_id` is written in exactly one place
(`routers/listen/conversations.py`, at desktop conversation creation) and only
when a stored meeting already overlaps that instant, so this is frequently
absent. It is an optimization, never the only path.

### `meeting_context_from_time_overlap(uid: str, started_at: Optional[datetime], finished_at: Optional[datetime]) -> Optional[CalendarMeetingContext]`

Time-overlap lookup against the user's stored meetings.

Independent of the Redis mapping and of any OAuth grant: it reads the same
`users/{uid}/meetings` collection that `POST /v1/calendar/meetings` writes.

## Internal functions

### `_is_messaging_call_app(app_name: str) -> bool`

### `_has_call_control(row: dict[str, Any]) -> bool`

### `_clean_line(raw_line: str) -> str`

### `_looks_like_person_name(value: str) -> bool`

A conservative person-name shape: 1-4 capitalised word-ish tokens.

Deliberately shape-only. It is a *filter* applied to candidates that already
came from a trusted source (a roster sentence, or a line corroborated by an
email local part); it is never sufficient on its own.

### `_split_roster(people: str) -> Iterable[str]`

Split "Ash Kalb and Boardy Boardman" / "A, B and C" into names.

### `_roster_names(text: str) -> Iterable[str]`

### `_emails(text: str) -> Iterable[str]`

### `_decorated_name_lines(text: str) -> Iterable[str]`

Every line that *could* be a name once tile decorations are stripped.

On its own this is the noisy set that produced the junk participants; callers
must corroborate each entry against an email local part before accepting it.

### `_row_identity_signal(text: str, row: Optional[dict[str, Any]] = None) -> int`

Rank rows by how much identity they carry, so the bounded budget is spent
on the pre-join/roster frames rather than on whichever frames happen to be
chronologically first.

### `_select_conferencing_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]`

### `_tile_token_ok(token: str) -> bool`

### `_tile_name(line: str) -> Optional[str]`

The name a call tile shows on this line, if the line is only a name.

### `_is_owner_name(name: str, owner_names: set[str], owner_locals: set[str]) -> bool`

### `_is_call_window_row(row: dict[str, Any]) -> bool`

A row whose own window is the video call, the only place a tile label shows.

Narrower than is_conferencing_row: a row recognised only by a Meet URL in its
OCR is often another page (a LinkedIn profile, a tab strip), and a messaging
app's recurring lines are its chat list. Messaging calls keep their own
window-title rule (_messaging_call_participants).

### `_title_part(part: str) -> str`

A window-title segment as it would read on screen: no unread counter, no trailing icon.

### `_row_text(row: dict[str, Any]) -> str`

### `_call_content(row: dict[str, Any]) -> str`

Exclude the browser tab strip before a visible Meet address, when present.

### `_screen_chrome_names(rows: list[dict[str, Any]]) -> set[str]`

### `_other_screen_participants(participants: list[MeetingParticipant], rows: list[dict[str, Any]], owner_names: Iterable[str], owner_emails: Iterable[str]) -> list[MeetingParticipant]`

### `_call_tile_labels(rows: list[dict[str, Any]], owner_names: Iterable[str], owner_emails: Iterable[str], *, agents: bool, current_only: bool = False) -> list[str]`

Names shown as call-tile labels, by persistence across the call's rows.

A candidate is a line that is only a 2-4 token capitalised name (tile
decorations stripped). It is accepted when it appears in at least
MIN_TILE_ROWS conferencing rows and at least MIN_TILE_ROW_SHARE of them, is
not the owner (their tile says "(You)", or it matches a supplied owner name
or email), not an AI agent, not part of a conferencing window title, and
not chrome that recurs across the non-call rows as well.

### `_messaging_call_participants(rows: list[dict[str, Any]]) -> list[MeetingParticipant]`

Name-shaped native-call window titles, only from windows that show call chrome.

Telegram/Discord/Slack/WhatsApp do not print Meet-style roster sentences. The
call window's title *is* the other party, but only when in-call chrome (mute /
end call / video) corroborates a live call. An open or browsed chat is not a call.

### `_as_utc(value: Any) -> Optional[datetime]`

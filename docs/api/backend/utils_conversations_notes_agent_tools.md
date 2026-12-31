# `utils.conversations.notes_agent_tools`

<small>`utils/conversations/notes_agent_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/notes_agent_tools.py)</small>

Read-only, owner-scoped tools and the prefetched evidence packet for agentic notes.

Authority is a notes *job*: the server binds the owner UID and conversation when
it builds the toolbox; no tool argument can name another owner, and no tool
writes. Records come through the same owner readers Dream's capability layer and
the meeting-context pack use (visibility, lock and screenshot-setting boundaries
included). Every read is bounded and best effort: a failed lookup returns an
error result to the model and never fails the notes.

**`MAX_RESULT_CHARACTERS`** = `6000`

**`SCREEN_TEXT_CHARACTERS`** = `300`

**`MAX_SCREEN_ROWS`** = `40`

**`MAX_WINDOW_HOURS`** = `12`

**`MAX_PEOPLE`** = `40`

**`MAX_TOP_WINDOWS`** = `15`


## class `ToolOutcome`

Decorators: `dataclass`

- **`content`** = `str`
- **`image`** = `Optional[NotesFrameImage]`

## class `NotesToolbox`

Tools for one owner's one conversation. Construct only from server-side state.

Decorators: `dataclass`

- **`uid`** = `str`
- **`conversation_id`** = `Optional[str]`
- **`started_at`** = `datetime`
- **`finished_at`** = `datetime`
- **`frames`** = `Sequence[NotesFrameImage]`
- **`seen_conversations`** = `set[str]`
- **`calls`** = `Counter`
- **`_search`** = `Any`
- **`_people`** = `Any`
- **`identity`** = `NotesIdentity | None`
- **`window`** = `ContextWindow`

### `__post_init__(self)`

### `names(self) -> frozenset[str]`

`@property`

### `async call(self, name: str, arguments: Mapping[str, Any]) -> ToolOutcome`

### `async get_screen_activity(self, start: Any = None, end: Any = None, query: str = '', limit: int = 25)`

### `async view_screenshot(self, frame_id: str = '')`

### `async get_calendar(self, start: Any = None, end: Any = None)`

### `async search_people(self, query: str = '', names: Any = None)`

### `async search_memories(self, query: str = '', limit: int = 8)`

### `async search_tasks(self, query: str = '', limit: int = 10)`

### `async search_past_meetings(self, query: str = '', person: str = '', start: Any = None, end: Any = None, limit: int = 6)`

### `async get_past_meeting(self, conversation_id: str = '')`

**Internal methods**

### `_window(self, start: Any, end: Any) -> tuple[datetime, datetime]`

### `async _load_people(self)`

### `async _owner_search(self, collection: str, query: str, limit: int, mode: str, **extra)`

## Functions

### `screen_result(rows: Sequence[Any], query: str = '', limit: int = 25) -> dict[str, Any]`

### `enrich_lookup_packet(packet: dict[str, Any], *, people_loader, capture_evidence: str) -> None`

Bounded People leads in the conversation block, never the shared/user prefix.

These records establish spelling/relationship only, never attendance or voice identity.
Calendar and screen context were already prefetched; do not manufacture lookup quotas.

### `prefetched_results(packet: Mapping[str, Any]) -> dict[str, ToolOutcome]`

### `calendar_row(meeting: Mapping[str, Any]) -> dict[str, Any]`

### `person_row(person: Mapping[str, Any]) -> dict[str, Any]`

### `owner_profile(uid: str) -> str`

### `build_packet(*, uid: str, conversation_id: Optional[str], started_at: datetime, finished_at: datetime, timezone_name: str, response_language: str, length: str, transcript_words: int, account_owner_name: Optional[str], task_intelligence_capture: bool, open_tasks: Sequence[Any], roster: Any, owner_names: Sequence[str] = (), background: Optional[str], frames: Sequence[NotesFrameImage], capture_sources: Sequence[str] = (), capture_evidence: str = '', people_cache: Optional[dict[str, Any]] = None) -> tuple[dict[str, Any], set[str]]`

The cheap lookups every agent run gets. Returns ``(packet, seen_conversation_ids)``.

Holds only per-conversation data; per-user context lives in the stable prefix.

## Internal functions

### `_as_utc(value: Any) -> Optional[datetime]`

A server-side stored instant in UTC (naive means UTC); unreadable values are ``None``.

### `_clip(value: Any, limit: int) -> str`

### `_bounded(value: Any) -> int`

### `_tool_outcome(result: Any) -> ToolOutcome`

### `_top_windows(rows: Sequence[Any]) -> list[str]`

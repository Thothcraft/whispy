# `utils.llm.conversation_prompt_context`

<small>`utils/llm/conversation_prompt_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/conversation_prompt_context.py)</small>

Pure production conversation context builder, independent of cache-route clients.

**`_ROSTER_KIND_LABELS`** = `{'owner': 'owner', 'human': 'human', 'ai_agent': 'ai agent'}`

**`TITLE_PERSON_MIN_TALK_SHARE`** = `0.1`

**`_OWNER_IDENTITY`** = `'\x00owner'`


## class `ConversationPromptPrefix`

Rendered prefix bytes plus the per-conversation routing key.

Consumers append their own instructions after these messages. Keeping this
value immutable prevents feature-specific text from leaking before the
explicit cache breakpoint.

Decorators: `dataclass(frozen=True)`

- **`conversation_id`** = `str`
- **`context`** = `str`
- **`transcript_segment_ids`** = `frozenset[str]`
- **`has_usable_content`** = `bool`
- **`shaped_context`** = `Optional[str]`
- **`title_people`** = `tuple[str, ...]`
- **`owner_names`** = `tuple[str, ...]`
- **`account_owner_name`** = `Optional[str]`
- **`known_spellings`** = `str`
- **`speaker_names`** = `tuple[tuple[str, Optional[str]], ...]`
- **`meeting_names`** = `tuple[str, ...]`
- **`transcript_body`** = `str`
- **`owner_call_speaker`** = `Optional[str]`
- **`call_tile_names`** = `tuple[str, ...]`
- **`call_tile_agent_names`** = `tuple[str, ...]`
- **`call_identity_ambiguous`** = `bool`

### `cache_key(self) -> str`

`@property`

### `cache_eligible(self) -> bool`

`@property`

### `messages(self, *, cache_enabled: bool) -> List[dict[str, Any]]`

## Functions

### `build_conversation_prompt_prefix(*, conversation_id: str, transcript: str, started_at: datetime, timezone_name: str, language_code: str, calendar_context: Optional[CalendarMeetingContext] = None, photos: Optional[List[ConversationPhoto]] = None, speaker_map: Optional[Mapping[Any, Optional[str]]] = None, transcript_segment_ids: Optional[Iterable[str]] = None, roster: Optional[MeetingRoster] = None, desktop_meeting_capture: bool = False, uid: Optional[str] = None, known_spellings: str = '') -> ConversationPromptPrefix`

Render the shared context prefix for conversation-wide LLM tasks.

``speaker_map`` (from ``conversation_transcript_and_speaker_map``) is rendered
once as compact ``spk <cluster> <name|?>`` metadata lines, so the transcript
below it can key turns by cluster instead of carrying ``Speaker N:`` labels the
model copies into titles (SCA-454).

``roster`` (the normalized ``MeetingRoster``) is the rich-meeting-notes path:
it replaces the calendar participant line with a factual PARTICIPANTS block
and uses the stricter speaker-binding guard. ``None`` renders the original
metadata byte-identically. ``desktop_meeting_capture`` marks the remote
audio channel as mixed, so a bound cluster is demoted to ``?`` when several
remote participants could share it.

## Internal functions

### `_transcript_has_source_content(transcript: str, source_ids: frozenset[str]) -> bool`

True when the compact transcript carries text beyond its structural headers.

A ``[<segment-id> <cluster>]`` opener only counts as a header when the id is
one of the conversation's own segment ids; the same bracketed shape for an
unknown id is user text.

### `_one_line(name: str) -> str`

A stored name as one line of plain text, so it cannot add a line to the prompt.

### `_title_people(source_map: Optional[Mapping[Any, Optional[str]]]) -> tuple[tuple[str, ...], tuple[str, ...]]`

Return ``(title_people, owner_names)`` for the general notes path.

Only the hard voice/tag bindings an owner-aware ``SpeakerMap`` (from
``conversation_transcript_and_speaker_map``) records can name someone: a bare
mapping names nobody rather than risk titling a note with its owner's name,
and a calendar name bound by elimination never reaches the title.

``owner_names`` is the real profile name whenever one is known, even with no
``is_user`` cluster: the owner can be addressed by name in any transcript.
The profile holds only a first name, so a person record whose name or first
token matches it is the owner's own record (a namesake is left unnamed too).

The rendered ``spk`` lines key on ``speaker_id`` alone while clusters are
``(speaker_id_scope, speaker_id)``: an id that is the owner anywhere, or whose
clusters name different people, is never named; other ids still are. Talk
share is speech time, or words when no segment carries timing.

### `_speaker_metadata_lines(speaker_names: Mapping[Any, Optional[str]], roster: MeetingRoster, desktop_meeting_capture: bool) -> List[str]`

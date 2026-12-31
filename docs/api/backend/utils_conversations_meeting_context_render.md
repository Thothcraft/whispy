# `utils.conversations.meeting_context_render`

<small>`utils/conversations/meeting_context_render.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_context_render.py)</small>

Pure production background-pack types and rendering; no retrieval imports.

**`MAX_CONTEXT_PACK_CHARACTERS`** = `6000`

**`MAX_PRIOR_MEETINGS_CHARACTERS`** = `1600`

**`MAX_PEOPLE_CHARACTERS`** = `900`

**`MAX_GOALS_CHARACTERS`** = `400`

**`MAX_MEMORIES_CHARACTERS`** = `850`

**`MAX_SCREEN_CHARACTERS`** = `2500`

**`MAX_SCREEN_MOMENTS_CHARACTERS`** = `900`

**`BACKGROUND_CONTEXT_HEADING`** = `'BACKGROUND CONTEXT (not part of this conversation)'`


## class `PriorMeetingNote`

Decorators: `dataclass(frozen=True)`

- **`title`** = `str`
- **`date_label`** = `str`
- **`gist`** = `str`
- **`open_items`** = `tuple[str, ...]`
- **`source_id`** = `Optional[str]`
- **`started_at`** = `Optional[datetime]`

## class `PersonFact`

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`relationship`** = `Optional[str]`
- **`notes`** = `Optional[str]`
- **`aliases`** = `tuple[str, ...]`
- **`emails`** = `tuple[str, ...]`

## class `MeetingContextPack`

Decorators: `dataclass(frozen=True)`

- **`prior_meetings`** = `tuple[PriorMeetingNote, ...]`
- **`people_facts`** = `tuple[PersonFact, ...]`
- **`goals`** = `tuple[str, ...]`
- **`memories`** = `tuple[str, ...]`
- **`screen_text`** = `str`
- **`screen_moments`** = `tuple[str, ...]`
- **`screen_rows`** = `tuple[Mapping[str, Any], ...]`
- **`owner_profile`** = `str`
- **`owner_memories`** = `str`

### `empty(self) -> bool`

`@property`

## Functions

### `truncate_context_text(value: str, limit: int) -> str`

### `render_meeting_context_pack(pack: Optional[MeetingContextPack]) -> str`

Render the pack as the dynamic BACKGROUND CONTEXT block, <= 6000 chars.

## Internal functions

### `_render_part(lines: Iterable[str], cap: int) -> str`

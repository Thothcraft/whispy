# `utils.mcp_server.helpers`

<small>`utils/mcp_server/helpers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/helpers.py)</small>

Parsing and projection helpers shared by hosted MCP tool handlers.

**`OPTIONAL_CARD_FIELDS`** = `('kind', 'shown_on_home', 'summary_covers_through')`

**`CONVERSATION_KINDS`** = `('conversation', 'voice_work', 'media', 'background')`


## class `TranscriptPage`

Decorators: `dataclass(frozen=True)`

- **`segments`** = `List[Dict[str, Any]]`
- **`total_segments`** = `int`
- **`next_position`** = `Optional[Dict[str, int]]`

## Functions

### `parse_mcp_date(value: Optional[str], field: str) -> Optional[datetime]`

Parse a yyyy-mm-dd MCP argument into a UTC-anchored datetime, or None when absent.

Data stores (Firestore conversation ``created_at``/action-item ``due_at``, the vector
index, screen-activity timestamps) all operate in UTC. A naive parse would be
interpreted in the server's local timezone and shift the filter window by the UTC
offset, so anchor to UTC midnight (matching the integration-router convention).

### `conversation_participants(conversation: Dict[str, Any], *, include_display: bool = True) -> Dict[str, Any]`

Expose stored speaker mappings, without guessing names from prose.

### `conversation_card(conversation: Dict[str, Any], *, include_display: bool = True, include_participants: bool = True) -> Dict[str, Any]`

### `conversation_state_fields(conversation: Dict[str, Any]) -> Dict[str, Any]`

Where a conversation is in its life and what kind of talk it is.

``status`` says whether a by-id read is still live (lists hold completed
conversations only). ``kind`` separates the wearer's own conversations from
media and other people's background talk; ``shown_on_home`` is the positive
form of the stored Home-hiding flag. ``duration_seconds`` is the shared
duration (transcript speech span, or the wall window for a transcript-free
record such as a photo-only capture) where the transcript is loaded; it is null
on list cards, which load no transcript, because there the wall window can
start long before speech.

### `public_transcript_timing(fields: Dict[str, Any]) -> Dict[str, Any]`

Clamp public offsets without changing the source's pinned live clock.

A wholly pre-origin line remains text with a zero-duration, unplaced window;
it does not supply a playback interval. Search millisecond aliases agree.

### `bounded_transcript_segments(segments: Any, *, max_segments: int, max_chars: int, extra_keys: Tuple[str, ...] = (), speaker_display: Any = None) -> Tuple[List[Dict[str, Any]], bool]`

### `transcript_page(segments: Any, *, max_segments: int, max_chars: int, offset: int = 0, char_offset: int = 0) -> TranscriptPage`

Page the already hydrated transcript without losing clipped text.

Keep whole segments together when possible. A segment larger than a page
continues at a character position across text then original_text; explicit
field offsets let clients reassemble those fragments without guessing.
Speaker identities are resolved against the full transcript on every page.

### `conversation_call_fields(conversation: Dict[str, Any]) -> Dict[str, Any]`

Expose persisted call evidence only; unknown stays null.

### `select_card_fields(card: Dict[str, Any], fields: Any) -> Dict[str, Any]`

Optional lean card projection, with identity retained for reconciliation.

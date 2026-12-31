# `utils.mcp_server.detail_views`

<small>`utils/mcp_server/detail_views.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/detail_views.py)</small>

Outline-first and compact views over hosted MCP conversation detail reads.

Paging itself lives in ``helpers.transcript_page`` and ``detail_cursors``. This
module adds the steps an agent takes before and while paging a long
conversation:

- ``view="outline"`` returns the card plus the stored note sections, each
  anchored to the span of transcript segments it cites, and no transcript;
- ``offset`` starts a transcript read at a segment index, for example a
  section's ``first_segment``;
- ``format="lines"`` renders a page as one ``[h:mm:ss] Speaker: text`` line per
  speaker turn, about a third of the size of the per-segment JSON.

**`FORMATS`** = `('segments', 'lines')`

**`VIEWS`** = `('transcript', 'outline')`

**`OFFSET_MAX`** = `1000000`

**`SECTION_HEADING_MAX_CHARS`** = `200`

**`OUTLINE_MAX_SECTIONS`** = `100`

**`_PAGES_LABELS`** = `['tool', 'view', 'format', 'position', 'more']`

**`MCP_TRANSCRIPT_PAGES_TOTAL`** = `_pages_counter()`


## Functions

### `parse_choice(arguments: Dict[str, Any], name: str, choices: Tuple[str, ...]) -> str`

### `start_offset(arguments: Dict[str, Any]) -> Optional[int]`

The explicit segment index to start at, or None when the read starts at the beginning or a cursor.

The cursor holds the exact position, so an agent resending its original offset
with it does not restart the read. Out-of-range values are errors, not clamped.

### `readable_segments(segments: Any) -> List[Dict[str, Any]]`

The segments paging indexes: dict rows only, in stored order (as ``helpers.transcript_page``).

### `outline_sections(conversation: Dict[str, Any]) -> List[Dict[str, Any]]`

Stored note sections, each anchored to the span of transcript segments it cites.

Returns at most ``OUTLINE_MAX_SECTIONS + 1`` entries, so the caller can report
``sections_truncated`` without walking an unbounded stored list.

### `render_lines(items: List[Dict[str, Any]]) -> str`

One line per speaker turn: consecutive segments of one speaker are joined.

Turns join only when both the canonical ``speaker_key`` and the label match:
two people who share a label (two contacts with one name) stay apart, and so
do rows of one diarization cluster whose names were corrected per segment. A
continued fragment of an oversized segment joins the previous line, so a
reassembled page reads as the speaker said it.

### `lines_fields(items: List[Dict[str, Any]]) -> Dict[str, Any]`

The lines rendering of a page, with the segment indexes it covers for citing and re-reading.

### `rendered_segments(conversation: Dict[str, Any], fmt: str) -> Dict[str, Any]`

The conversation as the chosen format pages it.

``lines`` renders ``text`` only, so it pages over ``text`` only: otherwise a page
boundary inside ``original_text`` would spend continuation calls on lines with
no speech. Returns a shallow copy; the fetched document is not changed.

### `count_page(tool: str, view: str, fmt: str, first: bool, more: bool) -> None`

## Internal functions

### `_pages_counter() -> Counter`

Module-reload-safe: isolated handler loads reuse the one registered collector.

### `_seconds(value: Any) -> Optional[float]`

### `_clock(seconds: Any) -> str`

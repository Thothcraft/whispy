# `utils.retrieval.tools.screen_activity_tools`

<small>`utils/retrieval/tools/screen_activity_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/screen_activity_tools.py)</small>

Tools for accessing screen/computer activity data from the desktop app.

**`_KEYWORD_STOPWORDS`** = `frozenset({'a', 'an', 'the', 'and', 'or', 'of', 'in', 'on', 'at', 'to', 'for', 'with', 'was', 'were', 'is', 'are', 'be',`

**`MAX_APPS_FOR_LLM`** = `50`

**`MAX_RESULT_CHARS`** = `60000`

**`MAX_CHAT_EVIDENCE_REFERENCES`** = `24`

**`MAX_SCREEN_EVIDENCE_ID_CHARS`** = `96`

**`MAX_SCREEN_EVIDENCE_TITLE_CHARS`** = `160`

**`MAX_SCREEN_EVIDENCE_SUMMARY_CHARS`** = `600`

**`MAX_SCREEN_EVIDENCE_TIMESTAMP_MS`** = `253402300799999`

**`_SAFE_SCREEN_EVIDENCE_ID_RE`** = `re.compile('^[A-Za-z0-9][A-Za-z0-9._~-]*$')`


## Functions

### `get_screen_activity_tool(start_date: Optional[str] = None, end_date: Optional[str] = None, app_filter: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Get a summary of the user's screen/computer activity for a date range.

Use this for questions like "what did I do on my computer today/this week?" or
"which apps did I use?". Shows per-app observation counts and sampled window titles.
These are synced screen observations, not measured usage durations or proof of intent.

Requires the Omi desktop app to be installed and running.

Args:
    start_date: Optional start of the range, ISO 8601 (e.g. "2025-01-15T00:00:00-08:00"). Offsets are
        converted; a time without an offset is in the user's timezone. Omit start_date and end_date to use
        the attached chat timeframe, or the last 24 hours.
    end_date: Optional end of the range, same format.
    app_filter: Optional app name to filter to a single application

Returns:
    Formatted summary of screen activity by app.

### `search_screen_activity_tool(query: str, start_date: Optional[str] = None, end_date: Optional[str] = None, limit: int = 10, config: RunnableConfig = None) -> str`

`@tool`

Search the user's screen/computer activity using vectors when available, otherwise keywords.

Vector search can find related concepts. Keyword fallback matches content terms
(stopwords ignored) and scans at most 500 recent screens in the date window
(default last 7 days). Use concise keywords.

**When to use:**
- "When was I last working on the budget spreadsheet?"
- "Find when I was looking at that Python error"
- "When did I last use Figma for the landing page design?"
- "Show me when I was reading about machine learning"

**When NOT to use:**
- General "what did I do" questions (use get_screen_activity_tool)
- Questions about spoken conversations (use search_conversations_tool)

Args:
    query: Natural language description of what to search for in screen content
    start_date: Optional start date filter, ISO 8601; offsets are converted and a time without an
        offset is in the user's timezone
    end_date: Optional end date filter, same format
    limit: Number of results to return (default 10, max 20)

Returns:
    Matching screen activity entries with timestamps, app names, and text snippets.

## Internal functions

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.

### `_chat_context_window(config: Any, clock: DisplayClock) -> ContextWindow`

The chat turn's window: the attached chat timeframe when the client sent one, else the last 24 hours.

Harness tool rule 1: a time-range tool defaults to the run's context window. Chat shows the
model local times labelled with their zone, so naive scope bounds are read in that zone.

### `_get_uid(config: RunnableConfig) -> Optional[str]`

### `_evidence_references(config: RunnableConfig) -> Optional[List[Any]]`

Return the caller-owned evidence sink when this tool is running in agentic chat.

The sink is deliberately optional: direct tool callers and older clients keep the
existing text-only result.  Agentic chat passes the same list through both the
RunnableConfig and ``agent_config_context``; use the former when present so direct
unit/tool invocations are observable as well.

### `_validated_screen_evidence_id(value: Any) -> Optional[str]`

Accept only bounded, delimiter-safe screen activity document IDs.

### `_normalized_captured_at_ms(value: Any) -> Optional[int]`

Normalize screen-vector timestamps to non-negative Unix milliseconds.

### `_bounded_relevance(value: Any) -> str`

Format vector relevance without allowing malformed non-finite values into text.

### `_bounded_evidence_text(value: Any, limit: int) -> str`

Make display-only evidence strings compact and single-line.

### `_format_screen_untrusted_fields(*, ocr_text: str, raw_ocr: Any, window_title: str, raw_window_title: Any, lookup_failed: bool) -> Tuple[str, bool]`

Format OCR and title excerpts, returning whether a trust legend is needed.

### `_append_screen_evidence_reference(evidence_references: Optional[List[Any]], *, screenshot_id: Any, captured_at_ms: Optional[int], app_name: Any, window_title: Any, ocr_preview: Any) -> bool`

Admit one metadata-only screen reference into the shared bounded envelope.

### `_cap_apps_for_llm(apps: List[Tuple[str, Dict[str, Any]]]) -> Tuple[List[Tuple[str, Dict[str, Any]]], bool]`

Keep at most ``MAX_APPS_FOR_LLM`` apps for the chat model.

Apps arrive sorted by observation count descending. Returns
``(capped_list, truncated)`` where ``truncated`` is True when some apps were dropped.

### `_bounded_screen_activity_result(result: str, truncated: bool) -> str`

Apply a hard character budget and, when the set was truncated, append a note telling the
model to summarize what it has and to offer to narrow, so it answers instead of freezing.

When clipping for size, cut back to the start of the last complete app record so a partial app
block is never left dangling (each record starts with "**<app>**" on its own line, matching the
record-boundary clipping the conversations tool uses). If the first (or only) record is itself
larger than the budget, keep the hard-clipped text so its data is still returned truncated rather
than dropping every app down to just the summary header.

The note deliberately does not state a total count: callers may pass an already-paginated
page whose length is not the true total, so claiming a total would mislead (cubic on #8527).

### `_keyword_screen_matches(uid: str, query: str, start_ts: Optional[int], end_ts: Optional[int], limit: int) -> Tuple[List[Dict[str, Any]], int]`

Bounded keyword recall; Firestore timestamps use sortable UTC strings.

### `_keyword_fallback(uid: str, query: str, start_ts: Optional[int], end_ts: Optional[int], limit: int, reason: str) -> Tuple[Optional[List[Dict[str, Any]]], int]`

### `_parse_csv_tokens(raw: Optional[str]) -> List[str]`

Fail-closed CSV env parsing: whitespace-only and empty tokens are ignored.

### `_env_flag_enabled(name: str, *, default: bool) -> bool`

### `_screen_vectors_disabled(uid: str) -> bool`

Server-owned account opt-out; absent configuration preserves existing accounts.

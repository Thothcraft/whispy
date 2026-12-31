# `utils.retrieval.tools.conversation_tools`

<small>`utils/retrieval/tools/conversation_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/conversation_tools.py)</small>

Tools for accessing user conversations.

**`MAX_CONVERSATIONS_FOR_LLM`** = `100`

**`MAX_RESULT_CHARS`** = `60000`


## Functions

### `get_conversations_tool(start_date: Optional[str] = None, end_date: Optional[str] = None, limit: int = 20, offset: int = 0, include_discarded: bool = False, statuses: Optional[str] = 'processing,completed', max_transcript_segments: int = 0, include_transcript: bool = True, include_timestamps: bool = False, config: RunnableConfig = None) -> str`

`@tool`

Retrieve user conversations with complete details including transcripts, summaries, and metadata.

Use this tool when:
- User asks about recent conversations or specific time periods
- You need conversation transcripts to answer questions
- User wants to review what they discussed

**IMPORTANT for summarization queries:**
When user asks for weekly, monthly, or yearly summaries/overviews:
- Set a high limit (e.g. 200) and max_transcript_segments=0 to retrieve summaries without transcripts
- For very wide ranges the result is automatically capped to the most recent conversations so it cannot
  overflow context; summarize what is returned and offer to narrow the range if the user needs more detail
Examples: "summarize my week", "what did I do this month", "recap my year"

Transcript retrieval guidance:
- By default (max_transcript_segments=0), no transcript segments are included
- Only increase max_transcript_segments when user explicitly needs transcript content
- Use reasonable limits (10-50 segments) for most queries - this usually covers key parts

Args:
    start_date: Filter conversations after this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T15:00:00-08:00")
    end_date: Filter conversations before this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM, e.g. "2024-01-19T23:59:59-08:00")
    limit: Number of conversations to retrieve (default: 20, max: 5000)
    offset: Pagination offset for retrieving additional conversations beyond the limit (default: 0)
    include_discarded: Include discarded conversations (default: False)
    statuses: Filter by processing status (default: "processing,completed")
    max_transcript_segments: Limit transcript segments per conversation (default: 0=none, suggest 10-50, max: 1000, -1=full transcript)
    include_transcript: Include full transcript (default: True)
    include_timestamps: Add timestamps to transcript segments (default: False)
Returns:
    Formatted string with conversations including transcripts, summaries, action items, events, and attendees.

### `search_conversations_tool(query: str, start_date: Optional[str] = None, end_date: Optional[str] = None, limit: int = 5, max_transcript_segments: int = 0, include_transcript: bool = True, include_timestamps: bool = False, transcript_query: Optional[str] = None, transcript_cursor: Optional[str] = None, config: RunnableConfig = None) -> str`

`@tool`

Search conversations by topic/event or exact canonical conversation ID/share URL.

Natural-language queries search titles/summaries and indexed transcript chunks - USE THIS FOR EVENTS/INCIDENTS.
Canonical UUIDs and h.omi.me conversation links resolve to one exact conversation.

When asked to search transcripts or verify an exact spoken detail, set transcript_query to a few literal
words (e.g. "invoice", not "what was the invoice amount?"). This reads actual saved transcripts directly,
including unindexed old and new recordings, without relying on semantic search. Continue with the returned
transcript_cursor and unchanged query/dates until you find evidence or reach the end. A page with no match
is not a complete search. Never guess a detail after pushback; cite the returned verbatim source.

This tool combines exact keyword matching on conversation titles/summaries (best for proper names
like people or places) with AI embeddings that find semantically similar conversations even if
they don't contain the exact keywords. Perfect for finding when specific events happened or
conversations with a specific person (e.g. "When did I talk to Steph?").

**CRITICAL: Use this tool for EVENT/INCIDENT questions:**
- "When did a dog bite me?" → USE THIS TOOL
- "What happened at the party?" → USE THIS TOOL
- "When did I get injured?" → USE THIS TOOL
- "When did I meet John?" → USE THIS TOOL
- "What did I say about the accident?" → USE THIS TOOL
- Any "when did X happen?" or "what happened when Y?" questions → USE THIS TOOL

**When to use this tool:**
- Questions about SPECIFIC EVENTS or INCIDENTS that happened to the user
- Searching for concepts, themes, or topics (e.g., "discussions about personal growth", "health-related talks")
- Finding similar conversations even without exact keyword matches
- Broad subject searches (e.g., "what have I talked about regarding relationships?")
- Understanding overall themes or patterns in conversations

**When NOT to use this tool:**
- Not for recency/latest questions; use get_conversations_tool for those.
- For user preferences/facts (use get_memories_tool for "what's my favorite X?", "do I like Y?")

**Tip:** For best results, use descriptive phrases about the event or concept you're looking for.
A no-match result may reflect an unavailable or incomplete transcript index. Never infer
that a precise detail was absent from all recordings, and never guess an answer without
transcript or other cited evidence, even if the user asks you to check again.

Transcript retrieval guidance (same as other conversation tools):
- By default (max_transcript_segments=0), no transcript segments are included
- Only increase when user explicitly needs transcript content
- Use 20-50 segments for most queries
- Avoid -1 (full transcript) unless absolutely critical
- Maximum allowed is 1000 segments to prevent context overflow

Args:
    query: Natural language description of the concept/topic to search for (required)
    start_date: Filter conversations after this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM)
    end_date: Filter conversations before this date (ISO format in user's timezone: YYYY-MM-DDTHH:MM:SS+HH:MM)
    limit: Number of conversations to retrieve (default: 5, max: 20)
    max_transcript_segments: Limit transcript segments (default: 0=none, suggest 20-50 for normal use, max: 1000)
    include_transcript: Include full transcript (default: True)
    include_timestamps: Add timestamps to transcript segments (default: False)
    transcript_query: Literal words/phrase to search in saved transcripts directly, at most 200 characters.
    transcript_cursor: Opaque continuation from direct transcript search; omit for a new query/date scope.
Returns:
    Formatted string with matching conversations, including transcripts, summaries, action items, events, and
    metadata.

## Internal functions

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.

### `_scoped_conversation_fetch(uid: str, conversation_id: str, *, start_dt: Optional[datetime], end_dt: Optional[datetime], include_discarded: bool = False, statuses: Optional[List[str]] = None) -> Tuple[List[Dict[str, Any]], Optional[str]]`

Load one owned conversation and enforce the same visibility filters as list fetch.

### `_parse_exact_search_reference(query: str) -> Optional[str]`

### `_cap_conversations_for_llm(conversations: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], int, bool]`

Keep at most ``MAX_CONVERSATIONS_FOR_LLM`` conversations for the chat model.

The DB returns conversations newest-first, so this keeps the most recent ones. Returns
``(capped_list, total_found, truncated)`` where ``truncated`` is True when some were dropped.

### `_date_scope(start_dt: Optional[datetime], end_dt: Optional[datetime], clock: DisplayClock) -> str`

### `_withheld_conversation_notes(locked: int = 0, discarded: int = 0) -> str`

### `_owner_safe_conversation_rows(conversations: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[str, str]]`

Copy rows for transcript excerpt rebuilding after applying the shared owner gate.

### `_bounded_result(result: str, total_found: int, truncated: bool, *, already_bounded: bool = False) -> str`

Apply a hard size budget and, when the range was truncated, append a note telling the model
to summarize what it has and offer to narrow, so it answers instead of freezing (#4927).

### `_render_addressable_conversations(conversations, *, configurable, admitted_ids = None, **render_options) -> str`

Publish cards and refs only for records actually admitted to the model's budget.

A conversation already collected this turn keeps its citation number instead of gaining a
duplicate card.

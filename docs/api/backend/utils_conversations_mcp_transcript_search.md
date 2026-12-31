# `utils.conversations.mcp_transcript_search`

<small>`utils/conversations/mcp_transcript_search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/mcp_transcript_search.py)</small>

Transcript evidence for conversation search (MCP #6621 + in-app find/play).

Conversation indexes (Typesense title/overview, summary vectors) miss phrases that
live only in transcript segments. This module:

1. Uses summary vectors for MCP search and can merge legacy chunk hits in chat tools.
2. Builds grep-style transcript snippets from hydrated Firestore segments (with
   start/end for client seek-to-moment).
New transcript chunks are no longer indexed. Snippet extraction still runs on
returned conversations so clients get evidence for summary and keyword hits.

**`_TOKEN_RE`** = `re.compile('[^\\W_]+', re.UNICODE)`

**`_MAX_SNIPPET_CHARS`** = `2000`

**`TRANSCRIPT_EMBED_TIMEOUT_SECONDS`** = `5.0`

**`TRANSCRIPT_CHUNK_TIMEOUT_SECONDS`** = `5.0`

**`TRANSCRIPT_SEARCH_TIMEOUT_SECONDS`** = `8.0`


## class `ChatTranscriptSearch`

Bounded transcript candidates and whether the chunk index was queried.

Decorators: `dataclass(frozen=True)`

- **`rows`** = `List[Dict[str, Any]]`
- **`searched`** = `bool`

### `conversation_ids(self) -> List[str]`

`@property`

## Functions

### `merge_chat_conversation_ids(keyword_ids: Sequence[str], transcript_ids: Sequence[str], vector_ids: Sequence[str], limit: int) -> List[str]`

Preserve exact keyword rank while reserving space for transcript and summary evidence.

### `search_chat_transcript_chunks(uid: str, query: str, *, limit: int, starts_at: Optional[int], ends_at: Optional[int], query_vector: Optional[List[float]], index_available: bool, search_transcript_chunks: Callable[..., Any]) -> ChatTranscriptSearch`

Search the optional chunk index without making summary retrieval fail.

### `chat_transcript_excerpts(conversations: Sequence[Dict[str, Any]], search: ChatTranscriptSearch, *, max_excerpts: int = 5, max_chars: int = 1200, clock: DisplayClock = DisplayClock.utc()) -> Dict[str, str]`

Rebuild only authorized, non-discarded chunk hits from hydrated conversations.

### `chat_transcript_coverage_note(searched: bool) -> str`

### `build_transcript_match_snippets(segments: Sequence[Any], query: str, *, context_neighbors: int = 1, max_snippets: int = 3, max_chars: int = _MAX_SNIPPET_CHARS, center_match: bool = False, with_position: bool = False) -> List[Dict[str, Any]]`

Return grep-style transcript snippets for segments matching ``query``.

Each snippet includes surrounding neighbor lines (``context_neighbors``),
segment id when present, and start/end in both seconds and milliseconds.

### `merge_summary_and_transcript_ids(transcript_conversation_ids: Sequence[str], summary_vector_ids: Sequence[str], limit: int) -> List[str]`

Prefer transcript-chunk hits, then summary-vector hits; stable unique, capped.

### `async search_transcript_conversation_ids(uid: str, query: str, *, limit: int, starts_at: Optional[int] = None, ends_at: Optional[int] = None, search_transcript_chunks: Callable[..., Any], embed_query: Callable[[str], Awaitable[List[float]]]) -> List[str]`

Fail-open transcript-chunk → conversation ids (empty when index off / errors).

### `resolve_mcp_conversation_search_ids(uid: str, query: str, *, limit: int, starts_at: Optional[int] = None, ends_at: Optional[int] = None, query_vectors: Callable[..., List[str]], embed_query: Optional[Callable[[str], List[float]]] = None) -> List[str]`

Search summary vectors; transcript snippets are rebuilt after hydration.

### `merge_typesense_page_with_transcript_hits(typesense_ids: Sequence[str], transcript_ids: Sequence[str], *, page: int, per_page: int) -> List[str]`

On page 1, prefer spoken-word (transcript) hits, then Typesense title/overview.

Later pages keep Typesense order only so pagination stays stable without a
shared cursor across two indexes. Page 2 starts at the next Typesense page,
so a page-1 Typesense hit left out here would never be listed: transcript-only
hits take only the slots this page's Typesense hits leave under ``per_page``.

### `attach_match_snippets_to_conversations(conversations: Sequence[Any], query: str, *, max_chars: int = _MAX_SNIPPET_CHARS, with_position: bool = False) -> List[Dict[str, Any]]`

Copy conversations and attach ``match_snippets`` from transcript_segments.

## Internal functions

### `_normalize_text(value: str) -> str`

### `_query_terms(query: str) -> List[str]`

### `_short_terms(query_norm: str) -> List[str]`

### `_segment_matches(text: str, query_norm: str, terms: Sequence[str]) -> bool`

### `_all_terms_span(text: str, terms: Sequence[str]) -> Optional[Tuple[int, int]]`

Shortest ``[start, end)`` of ``text`` containing every term, or None.

### `_occurrences(text: str, term: str, cap: int = 64) -> List[int]`

### `_seconds_to_ms(value: Any) -> Optional[int]`

### `_as_segment_dicts(segments: Sequence[Any]) -> List[Dict[str, Any]]`

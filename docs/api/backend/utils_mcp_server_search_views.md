# `utils.mcp_server.search_views`

<small>`utils/mcp_server/search_views.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/search_views.py)</small>

How hosted MCP search finds conversations, and says how it found them.

``search_conversations`` asks two indexes for every query: summary vectors
(meaning) and the keyword index over titles and overviews (exact words). Each
result says which of them, and whether its transcript holds the words
(``match_basis``), and the response names every index that could not be asked
(``search_coverage``). A summary hit is never presented as quoted evidence:
only ``match_snippets`` quote the transcript.

``search_transcripts`` finds literal words in saved transcripts without any
index, one bounded page of records per call, and returns the segment index of
each hit so the agent can read around it with ``get_conversation_by_id``
``offset``.

**`SUMMARY`** = `'summary'`

**`KEYWORD`** = `'keyword'`

**`TRANSCRIPT`** = `'transcript'`

**`MATCH_BASES`** = `(SUMMARY, KEYWORD, TRANSCRIPT)`

**`TRANSCRIPT_QUERY_MAX_CHARS`** = `200`

**`TRANSCRIPT_SEARCH_DEFAULT_LIMIT`** = `10`

**`TRANSCRIPT_SEARCH_MAX_LIMIT`** = `20`

**`TRANSCRIPT_HITS_PER_CONVERSATION`** = `5`

**`TRANSCRIPT_HIT_MAX_CHARS`** = `400`

**`TRANSCRIPT_SCAN_SECONDS`** = `4.0`

**`TRANSCRIPT_SCAN_DOCUMENTS`** = `50`


## Functions

### `merge_search_ids(vector_ids: Sequence[str], keyword_ids: Sequence[str], limit: int) -> List[str]`

Rank ids both indexes found first, then alternate summary-only and keyword-only hits.

Each index keeps its own order. Alternating means a page full of summary hits
still leaves room for an exact title or overview match, and the reverse.

### `match_basis(cid: str, vector_ids: Iterable[str], keyword_ids: Iterable[str], has_snippets: bool) -> List[str]`

### `search_coverage(*, vectors_ok: bool, keyword_ok: bool) -> Tuple[str, List[str]]`

The indexes that answered, as a stable label plus the names of any that did not.

### `add_segment_indexes(snippets: List[Dict[str, Any]], segments: Any) -> List[Dict[str, Any]]`

Give each snippet the segment index ``get_conversation_by_id`` ``offset`` reads from.

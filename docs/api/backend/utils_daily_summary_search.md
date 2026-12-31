# `utils.daily_summary_search`

<small>`utils/daily_summary_search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/daily_summary_search.py)</small>

Plain-text search over a user's stored daily summaries (recaps).

No index and no vector search: callers pass a bounded, newest-first window of
summary documents and this module keeps the ones whose readable text contains
every whitespace-separated query term, case-insensitively.

**`DAILY_SUMMARY_SEARCH_WINDOW`** = `365`

**`_TEXT_FIELDS`** = `('headline', 'overview')`


## Functions

### `query_terms(query: str) -> List[str]`

Lower-cased, whitespace-separated terms; empty when the query is blank.

### `daily_summary_search_text(summary: Mapping[str, Any]) -> str`

The recap's human-readable text, lower-cased and newline-joined.

### `filter_daily_summaries(summaries: Iterable[Mapping[str, Any]], query: str, limit: int) -> List[Dict[str, Any]]`

Summaries whose text contains every query term, in input order, capped at ``limit``.

A blank query matches nothing.

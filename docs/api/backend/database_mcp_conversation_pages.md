# `database.mcp_conversation_pages`

<small>`database/mcp_conversation_pages.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_conversation_pages.py)</small>

Transcript-free conversation card reads for the hosted MCP surfaces.

Kept out of ``database/conversations.py`` (line-count ratchet): both the
legacy offset read and the ``(created_at DESC, __name__ DESC)`` keyset page
live here. The optional ``extra_field_paths`` widens the projection for the
REST surface (``apps_results``) without inflating the hosted tool reads.

**`MCP_CARD_PAGE_SCAN_BUDGET`** = `500`


## Functions

### `get_mcp_conversation_cards(uid: str, limit: int, offset: int, *, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[List[str]] = None, firestore_client: Any = None, extra_field_paths: Optional[Sequence[str]] = None, budget: Optional[ListReadBudget] = None) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)`

Return the transcript-free Firestore projection used by hosted MCP lists.

``offset`` skips stored rows. Tombstones still match the indexed filters
and are dropped in Python, so a full window that loses rows to them keeps
reading after its last row in keyset order until ``limit`` visible rows,
stream exhaustion, or the scan budget. Callers read a short result as the
end of the list. With the WQ6 lever, billed offset skips count toward a
hard per-call cap and an incomplete capped window raises instead of
claiming exhaustion. Refill windows request only the missing slots.

### `get_mcp_conversation_cards_page(uid: str, limit: int, *, after: Optional[Tuple[Any, str]] = None, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[List[str]] = None, firestore_client: Any = None, extra_field_paths: Optional[Sequence[str]] = None) -> Tuple[List[Dict[str, Any]], Optional[Tuple[Any, str]]]`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)`

Keyset page ordered ``(created_at DESC, __name__ DESC)`` for MCP lists.

Tombstones are dropped in Python, so the query walks raw windows until
``limit + 1`` visible rows, stream exhaustion, or the scan budget.
``after`` is the ``(created_at, doc id)`` position returned for the prior
page. The second return value is the resume position for the next page —
the last emitted row when a visible lookahead row exists (the lookahead
itself must not be skipped), the last scanned row when the budget stopped
the scan before the stream did, or ``None`` at the end of the stream.
With the WQ6 lever, every window fits the remaining raw-read budget and
requests only the visible slots still missing (including lookahead).

## Internal functions

### `_bounded_read_cap(uid: str) -> Optional[int]`

### `_require_cursor() -> None`

### `_card_field_paths(extra_field_paths: Optional[Sequence[str]]) -> List[str]`

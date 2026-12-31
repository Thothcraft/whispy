# `database.action_item_sync`

<small>`database/action_item_sync.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_sync.py)</small>

Incremental action-item feed ordered ``(updated_at ASC, __name__ ASC)``.

Kept out of ``database/action_items.py`` (line-count ratchet). Serves the
REST ``GET /v1/mcp/action-items?updated_since=`` sync feed and the matching
MCP tool path: a stable ascending keyset over persisted ``updated_at`` so a
client can pull only changes since its last watermark.

Deletes: action-item deletes are hard by default — a hard-deleted row leaves
no trace and is NOT emitted. Rows that do persist with ``deleted: true``
(soft tombstones written by retirement flows) are included so the client can
reconcile them; every emitted item carries its ``updated_at`` watermark.

## Functions

### `get_action_items_sync_page(uid: str, *, updated_since: Any = None, after: Optional[Tuple[Any, Any]] = None, limit: int, firestore_client: Any = None) -> Tuple[List[Dict[str, Any]], Optional[Tuple[Any, str]]]`

Return one ``(updated_at ASC, __name__ ASC)`` page of action items.

``updated_since`` bounds the feed to rows updated on/after that instant;
``after`` is the ``(updated_at, doc id)`` resume position from the prior
page. Fetches ``limit + 1`` so a resume position is only emitted when
another row actually exists — it is the last emitted row's position, so
the lookahead row is re-fetched rather than skipped. Documents missing
``updated_at`` cannot appear (the ordering field is absent), which is the
intended contract: they predate the sync surface.

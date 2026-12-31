# `utils.conversations.list_page_headers`

<small>`utils/conversations/list_page_headers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/list_page_headers.py)</small>

Pagination headers for ``GET /v1/conversations``; the list body keeps its shape.

``X-Omi-Conversation-Page-Size`` is the storage-row advance for the next
``offset``. Released apps (since #24541) already add it to their offset and
treat a value below the page size as the end, so a page cut short by a run of
hidden rows still advances past that run and keeps paging. It overrides the
membership projection's pre-suppression count, which was the same advance only
when no row was hidden. ``X-Omi-Has-More`` is ``false`` only at the end of the
query; ``X-Omi-Next-Cursor`` is set where the cursor lever is on.

**`HAS_MORE_HEADER`** = `'X-Omi-Has-More'`

**`NEXT_CURSOR_HEADER`** = `'X-Omi-Next-Cursor'`


## Functions

### `apply(response: Any, page: Mapping[str, Any]) -> None`

Copy a page collector's ``storage_rows``/``has_more``/``next_cursor`` onto the response.

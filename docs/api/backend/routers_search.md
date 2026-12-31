# `routers.search`

<small>`routers/search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/search.py)</small>

Global search support routes for the mobile search screen.

## Functions

### `async get_search_overview(uid: str = Depends(auth.get_current_user_uid)) -> SearchOverviewResponse`

`@router.get('/v1/search/overview', tags=['search'], response_model=SearchOverviewResponse)`

Counts for the global-search tiles shown before the user types.

Every count is a Firestore server-side aggregation and fails independently
(reported as null, so the tile shows no number rather than a false 0). Semantics:

- `starred`: starred, non-discarded, non-deleted conversations (same count as
  `GET /v1/conversations/count?starred=true`).
- `folders`: the user's folders in display order, each with its non-discarded,
  non-deleted conversation count.
- `recaps`: stored daily summaries.
- `memories`: approximation of the default memories list — active canonical
  memory items (Archive tier included), or the legacy collection when the
  account has no canonical items. See `count_default_visible_memories`.
- `people`: the people (speaker profiles) collection.
- `places`: conversations with a geolocation, discarded ones included (an
  exact non-discarded filter would need an undeclared composite index).

## Internal functions

### `_count_or_none(uid: str, field: str, count: Callable[[], int]) -> Optional[int]`

Run one count aggregation; a failure is logged and reported as None (the tile shows no number).

### `_list_folders(uid: str) -> List[FolderEntity]`

The user's folders in display order; empty when the read fails.

Read-only: unlike `GET /v1/folders`, this never initializes system folders.

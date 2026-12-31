# `routers.review`

<small>`routers/review.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/review.py)</small>

Default-off Review and entity pages. All storage is scoped to the auth uid.

**`_OPEN_LOOP_DATE`** = `re.compile('^\\d{4}-\\d{2}-\\d{2}$')`

**`_OPEN_LOOP_CARD_ID`** = `re.compile('^(ol-[0-9a-f]{16}|task-[A-Za-z0-9_-]{1,64})$')`


## Functions

### `require_review_surface()`

### `get_review_items(uid: str = ReadUser)`

`@router.get('/v1/review/items', response_model=ReviewItemsResponse, tags=['review'])`

### `answer_review_item(item_id: str, answer: ReviewAnswer, background_tasks: BackgroundTasks, uid: str = WriteUser)`

`@router.post('/v1/review/items/{item_id}/answer', response_model=ReviewAnswerReceipt, tags=['review'])`

### `get_review_items_v2(uid: str = ReadUser)`

`@router.get('/v2/review/items', response_model=ReviewItemsResponseV2, tags=['review'])`

### `answer_review_item_v2(item_id: str, answer: ReviewAnswerV2, background_tasks: BackgroundTasks, uid: str = WriteUser)`

`@router.post('/v2/review/items/{item_id}/answer', response_model=ReviewAnswerReceipt, tags=['review'])`

### `get_review_open_loops(uid: str = ReadUser, time_zone: str | None = Query(default=None, max_length=64))`

`@router.get('/v1/review/open-loops', response_model=OpenLoopCardsResponse, tags=['review'])`

The day's pending open-loop cards, at most the three the daily pass wrote.

The day is resolved exactly as the pass dated it for this uid (see
``open_loops_service.cards_display_day``), with a bounded fallback to the
previous day; the zone resolution follows the user usage endpoint: a valid
request zone, else the stored profile zone, else UTC.

### `answer_review_open_loop(date: str, card_id: str, request: OpenLoopAnswerRequest, uid: str = WriteUser)`

`@router.post('/v1/review/open-loops/{date}/{card_id}/answer', response_model=OpenLoopAnswerResponse, tags=['review'])`

### `get_review_changes(cursor: str | None = Query(default=None, max_length=256), uid: str = ReadUser)`

`@router.get('/v1/review/changes', response_model=ReviewChangesResponse, tags=['review'])`

### `undo_review_change(change_id: str, uid: str = WriteUser)`

`@router.post('/v1/review/changes/{change_id}/undo', response_model=ReviewChange, tags=['review'])`

### `redo_review_change(change_id: str, uid: str = WriteUser)`

`@router.post('/v1/review/changes/{change_id}/redo', response_model=ReviewChange, tags=['review'])`

### `get_entities(type: Literal['project'] = Query(...), uid: str = ReadUser)`

`@router.get('/v1/entities', response_model=EntitiesResponse, tags=['entity_pages'])`

### `get_entity_page(entity_id: str, uid: str = ReadUser)`

`@router.get('/v1/entities/{entity_id}/page', response_model=EntityPage, tags=['entity_pages'])`

### `correct_entity(entity_id: str, correction: EntityCorrection, uid: str = WriteUser)`

`@router.post('/v1/entities/{entity_id}/corrections', status_code=204, tags=['entity_pages'])`

### `get_conversation_entities(conversation_id: str, uid: str = ReadUser)`

`@router.get('/v1/conversations/{conversation_id}/entities', response_model=EntitiesResponse, tags=['entity_pages'])`

## Internal functions

### `_call(fn, *args, **kwargs)`

### `_valid_zone(value: str | None) -> str | None`

### `_valid_open_loop_date(value: str) -> bool`

# `routers.goals`

<small>`routers/goals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/goals.py)</small>

Goal tracking API endpoints.
Handles user goals with AI-powered suggestions and advice.

## class `ProgressExtractRequest(BaseModel)`

Request to extract progress from text.

- **`text`** = `str`

## class `ProgressExtractUpdateResponse(BaseModel)`

- **`goal_id`** = `str | None`
- **`goal_title`** = `str | None`
- **`previous_value`** = `float | int | str | None`
- **`new_value`** = `float | int | str | None`
- **`reasoning`** = `str`

## class `ProgressExtractResponse(BaseModel)`

- **`updated`** = `bool`
- **`reason`** = `str | None`
- **`updates`** = `List[ProgressExtractUpdateResponse]`

## Functions

### `get_current_goal(uid: str = Depends(auth.get_current_user_uid)) -> Optional[dict]`

`@router.get('/v1/goals', tags=['goals'], response_model=Optional[GoalResponse])`

Get the current active goal for the user (backward compatibility).

### `get_all_goals(include_ended: bool = Query(False), uid: str = Depends(auth.get_current_user_uid)) -> List[dict]`

`@router.get('/v1/goals/all', tags=['goals'], response_model=List[GoalResponse])`

Get all active goals; canonical clients opt into ended history.

### `get_canonical_goals(include_ended: bool = Query(False), uid: str = Depends(require_canonical_task_user)) -> List[dict]`

`@router.get('/v1/goals/canonical/list', tags=['goals'], response_model=List[GoalResponse])`

List goals through the generation-fenced universal task system.

### `create_goal(goal: GoalCreate, uid: str = Depends(auth.get_current_user_uid)) -> dict`

`@router.post('/v1/goals', tags=['goals'], response_model=GoalResponse)`

Create a durable goal without changing any other goal's focus or lifecycle.

### `create_canonical_goal(goal: GoalCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> dict`

`@router.post('/v1/goals/canonical', tags=['goals'], response_model=GoalResponse)`

Create a generation-scoped canonical goal with safe retry semantics.

### `focus_goal(goal_id: str, request: GoalFocusRequest, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> dict`

`@router.post('/v1/goals/{goal_id}/focus', tags=['goals'], response_model=GoalResponse)`

### `unfocus_goal(goal_id: str, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> dict`

`@router.delete('/v1/goals/{goal_id}/focus', tags=['goals'], response_model=GoalResponse)`

### `transition_goal_lifecycle(goal_id: str, request: GoalLifecycleRequest, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> dict`

`@router.post('/v1/goals/{goal_id}/lifecycle', tags=['goals'], response_model=GoalResponse)`

### `get_goal_detail(goal_id: str, uid: str = Depends(require_canonical_task_user)) -> GoalDetailProjection`

`@router.get('/v1/goals/{goal_id}/detail', tags=['goals'], response_model=GoalDetailProjection)`

### `append_goal_progress_event(goal_id: str, request: GoalProgressEventCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> GoalProgressEvent`

`@router.post('/v1/goals/{goal_id}/progress-events', tags=['goals'], response_model=GoalProgressEvent)`

### `list_goal_progress_events(goal_id: str, limit: int = Query(100, ge=1, le=500), uid: str = Depends(require_canonical_task_user)) -> list[GoalProgressEvent]`

`@router.get('/v1/goals/{goal_id}/progress-events', tags=['goals'], response_model=list[GoalProgressEvent])`

### `update_goal(goal_id: str, updates: GoalUpdate, uid: str = Depends(auth.get_current_user_uid)) -> dict`

`@router.patch('/v1/goals/{goal_id}', tags=['goals'], response_model=GoalResponse)`

Update an existing goal.

### `update_goal_progress(goal_id: str, current_value: float = Query(..., description='New progress value', allow_inf_nan=False), uid: str = Depends(auth.get_current_user_uid)) -> dict`

`@router.patch('/v1/goals/{goal_id}/progress', tags=['goals'], response_model=GoalResponse)`

Update the progress value of a goal.

### `get_goal_history(goal_id: str, days: HistoryDays = 30, uid: str = Depends(auth.get_current_user_uid)) -> List[dict]`

`@router.get('/v1/goals/{goal_id}/history', tags=['goals'], response_model=List[GoalHistoryEntryResponse])`

Get progress history for a goal.

### `delete_goal(goal_id: str, uid: str = Depends(auth.get_current_user_uid)) -> dict`

`@router.delete('/v1/goals/{goal_id}', tags=['goals'], response_model=GoalDeleteResponse, deprecated=True)`

Released compatibility route: soft-abandon and retain links. Use the lifecycle route for explicit disposition.

### `suggest_goal(uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'goals:suggest'))) -> dict`

`@router.get('/v1/goals/suggest', tags=['goals'], response_model=GoalSuggestionResponse)`

Generate an AI-suggested goal based on user's memories and conversations.

### `get_goal_advice(goal_id: str, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'goals:advice'))) -> dict`

`@router.get('/v1/goals/{goal_id}/advice', tags=['goals'], response_model=AdviceResponse)`

Get AI-generated actionable advice for achieving a goal.

### `get_current_goal_advice(uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'goals:advice'))) -> dict`

`@router.get('/v1/goals/advice', tags=['goals'], response_model=AdviceResponse)`

Get AI-generated advice for the current active goal.

### `extract_and_update_progress(request: ProgressExtractRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'goals:extract')), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform')) -> dict`

`@router.post('/v1/goals/extract-progress', tags=['goals'], response_model=ProgressExtractResponse)`

Extract goal progress from conversation/chat text and update if found.
Uses LLM to understand context and extract numeric progress.

### `get_goal_by_id(goal_id: str, uid: str = Depends(auth.get_current_user_uid)) -> dict`

`@router.get('/v1/goals/{goal_id}', tags=['goals'], response_model=GoalResponse)`

Fetch a single goal by id.

The list routes cap how many goals are returned, and update/delete/progress/history/advice
already address a goal by id, so this exposes the matching read for one goal (404 if it does
not exist or belongs to another user).

## Internal functions

### `_raise_goal_store_error(exc: Exception) -> None`

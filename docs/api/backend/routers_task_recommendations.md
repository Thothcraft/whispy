# `routers.task_recommendations`

<small>`routers/task_recommendations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/task_recommendations.py)</small>

Canonical task feedback and What Matters Now APIs.

## Functions

### `get_what_matters_now(request_context: Request, device_id: Optional[str] = Query(default=None, min_length=1, max_length=128), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/what-matters-now', response_model=WhatMattersNowProjection, tags=['task-intelligence'])`

### `evaluate_what_matters_now(request: EvaluationRequest, request_context: Request, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/what-matters-now/evaluate', response_model=WhatMattersNowProjection, tags=['task-intelligence'])`

### `register_intervention(request: InterventionCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/task-intelligence/interventions', response_model=InterventionRecord, tags=['task-intelligence'])`

### `create_feedback(request: FeedbackCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/task-intelligence/feedback', response_model=FeedbackRecord, tags=['task-intelligence'])`

### `create_outcome(request: OutcomeCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/task-intelligence/outcomes', response_model=OutcomeRecord, tags=['task-intelligence'])`

### `replace_context_snapshot(request: NormalizedContextSnapshot, request_context: Request, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/task-intelligence/context-snapshot', response_model=SnapshotReceipt, tags=['task-intelligence'])`

### `replace_open_loop_snapshot(request: OpenLoopSnapshot, request_context: Request, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/task-intelligence/open-loop-snapshot', response_model=SnapshotReceipt, tags=['task-intelligence'])`

### `get_evaluation_debug_projection(request_context: Request, evaluation_id: str, x_omi_debug: Annotated[bool, Header(alias='X-Omi-Debug')] = False, device_id: Optional[str] = Query(default=None, min_length=1, max_length=128), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-intelligence/debug/evaluations/{evaluation_id}', response_model=DecisionDebugProjection, tags=['task-intelligence'])`

## Internal functions

### `_live_judgment() -> LiveRecommendationJudgment`

### `_raise_store_error(exc: Exception) -> NoReturn`

### `_rollout(uid: str)`

### `_require_product(uid: str)`

### `_require_same_product_rollout(uid: str, initial_rollout) -> None`

### `_require_mutation_generation(uid: str, account_generation: int) -> None`

### `_require_evaluation_ingress(uid: str)`

### `_require_evaluation_generation(uid: str, account_generation: int)`

### `_bound_device_id(request: Request, requested_device_id: Optional[str], *, required: bool) -> Optional[str]`

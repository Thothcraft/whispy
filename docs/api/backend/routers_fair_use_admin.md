# `routers.fair_use_admin`

<small>`routers/fair_use_admin.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/fair_use_admin.py)</small>

Admin endpoints for fair-use management.

**`ADMIN_KEY`** = `os.getenv('ADMIN_KEY', '')`

**`SUPPORT_EMAIL`** = `'team@basedhardware.com'`


## class `FairUseLimitsResponse(BaseModel)`

- **`daily_hours`** = `float`
- **`three_day_hours`** = `float`
- **`weekly_hours`** = `float`

## class `FairUseUsagePctResponse(BaseModel)`

- **`daily`** = `float`
- **`three_day`** = `float`
- **`weekly`** = `float`

## class `FairUseDailyGenerationsBudgetResponse(BaseModel)`

- **`daily_limit_ms`** = `int`
- **`used_ms`** = `int`
- **`remaining_ms`** = `int`
- **`exhausted`** = `bool`
- **`resets_at`** = `Optional[str]`

## class `FairUseStatusResponse(BaseModel)`

- **`stage`** = `str`
- **`case_ref`** = `str`
- **`speech_hours_today`** = `float`
- **`speech_hours_3day`** = `float`
- **`speech_hours_weekly`** = `float`
- **`limits`** = `FairUseLimitsResponse`
- **`usage_pct`** = `FairUseUsagePctResponse`
- **`dg_budget`** = `FairUseDailyGenerationsBudgetResponse`
- **`message`** = `str`

## class `PublicFairUseCaseStatusResponse(BaseModel)`

- **`case_ref`** = `str`
- **`stage`** = `str`
- **`message`** = `str`
- **`created_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`support_email`** = `str`

## class `FlaggedUsersResponse(BaseModel)`

Admin dashboard: users with active fair-use enforcement.

- **`users`** = `list[Dict[str, Any]]`
- **`fair_use_enabled`** = `bool`

## class `FairUseUserDetailResponse(BaseModel)`

Admin per-user fair-use detail.

- **`uid`** = `str`
- **`state`** = `Dict[str, Any]`
- **`events`** = `list[Dict[str, Any]]`
- **`current_speech_ms`** = `Dict[str, int]`

## class `FairUseSetStageResponse(BaseModel)`

Ack for manual stage update; preserves the stage value.

- **`status`** = `str`
- **`stage`** = `str`

## class `FairUseCaseLookupResponse(BaseModel)`

A fair-use event located by case reference (support team lookup).

The Firestore event document carries dynamic fields beyond uid/event_id;
extra='allow' passes them through without modelling every key.

- **`model_config`** = `ConfigDict(extra='allow')`
- **`uid`** = `str`
- **`event_id`** = `str`

## Functions

### `get_flagged_users(admin_id: str = Depends(_verify_admin_key), stage: Optional[str] = None, limit: int = Query(default=50, le=200))`

`@router.get('/v1/admin/fair-use/flagged', tags=['admin'], response_model=FlaggedUsersResponse)`

Get users with active fair-use enforcement.

### `get_user_fair_use_detail(uid: str, admin_id: str = Depends(_verify_admin_key))`

`@router.get('/v1/admin/fair-use/user/{uid}', tags=['admin'], response_model=FairUseUserDetailResponse)`

Get detailed fair-use state and events for a specific user.

### `resolve_event(uid: str, event_id: str, admin_id: str = Depends(_verify_admin_key), notes: str = Query(default=''))`

`@router.post('/v1/admin/fair-use/user/{uid}/resolve-event/{event_id}', tags=['admin'], response_model=StatusResponse)`

Mark a fair-use event as resolved.

### `reset_user_fair_use(uid: str, admin_id: str = Depends(_verify_admin_key))`

`@router.post('/v1/admin/fair-use/user/{uid}/reset', tags=['admin'], response_model=StatusResponse)`

Reset a user's fair-use state to clean.

### `set_user_stage(uid: str, stage: str = Query(...), admin_id: str = Depends(_verify_admin_key))`

`@router.post('/v1/admin/fair-use/user/{uid}/set-stage', tags=['admin'], response_model=FairUseSetStageResponse)`

Manually set a user's enforcement stage.

### `lookup_case(case_ref: str, admin_id: str = Depends(_verify_admin_key))`

`@router.get('/v1/admin/fair-use/case/{case_ref}', tags=['admin'], response_model=FairUseCaseLookupResponse)`

Look up a fair-use event by case reference (for support team).

### `get_public_case_status(case_ref: str)`

`@router.get('/v1/fair-use/case/{case_ref}/status', tags=['fair_use'], dependencies=[Depends(rate_limit_dependency('fair_use_case_status', requests_per_window=10, window_seconds=60))], response_model=PublicFairUseCaseStatusResponse)`

Public unauthenticated endpoint: look up case status by reference.

Returns only non-sensitive info: stage, message, timestamps, support email.
No usage data or user identity exposed.

### `get_my_fair_use_status(uid: str = Depends(get_current_user_uid))`

`@router.get('/v1/fair-use/status', tags=['fair_use'], response_model=FairUseStatusResponse)`

User-facing endpoint: see your own fair-use status and speech usage.

## Internal functions

### `_verify_admin_key(x_admin_key: str = Header(..., alias='X-Admin-Key')) -> str`

Validate admin key from request header using constant-time comparison.

Returns a short hash of the key for audit logging (not the key itself).

### `_user_facing_message(stage: str, case_ref: str = '') -> str`

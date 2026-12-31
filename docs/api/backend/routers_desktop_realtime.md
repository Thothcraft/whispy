# `routers.desktop_realtime`

<small>`routers/desktop_realtime.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_realtime.py)</small>

**`_OPENAI_CLIENT_SECRETS_URL`** = `'https://api.openai.com/v1/realtime/client_secrets'`

**`_GEMINI_AUTH_TOKENS_URL`** = `'https://generativelanguage.googleapis.com/v1alpha/auth_tokens'`

**`_OPENAI_REALTIME_MODEL`** = `'gpt-realtime-2'`

**`_GEMINI_LIVE_MODEL`** = `'models/gemini-3.1-flash-live-preview'`

**`_SESSION_START_WINDOW_MIN`** = `2`

**`_SESSION_MAX_MIN`** = `30`

**`REALTIME_HUB_TURN_QUOTA_SOURCE`** = `'desktop_realtime_turn'`


## class `MintRequest(BaseModel)`

- **`provider`** = `StrictStr`

## class `UsageReport(BaseModel)`

- **`provider`** = `StrictStr`
- **`model`** = `StrictStr`
- **`turn_id`** = `StrictStr`
- **`input_text_tokens`** = `StrictInt`
- **`input_audio_tokens`** = `StrictInt`
- **`input_cached_tokens`** = `StrictInt`
- **`output_text_tokens`** = `StrictInt`
- **`output_audio_tokens`** = `StrictInt`
- **`context_plan_id`** = `StrictStr`
- **`stable_cache_identity`** = `StrictStr`
- **`dynamic_context_identity`** = `StrictStr`
- **`context_cache_replaced`** = `bool`

## Functions

### `async mint_session(request: MintRequest, uid: str = Depends(get_current_user_uid)) -> JSONResponse`

`@router.post('/v2/realtime/session')`

### `async report_usage(report: UsageReport, uid: str = Depends(get_current_user_uid)) -> Response`

`@router.post('/v2/realtime/usage', status_code=204)`

## Internal functions

### `_error(status_code: int, reason: str, message: str, provider: str | None = None, code: str | None = None, upstream_status_code: int | None = None, retryable: bool = False) -> JSONResponse`

### `_upstream_error(provider: str, status_code: int, body: str) -> JSONResponse`

### `async _post_json(url: str, provider: str, headers: dict[str, str], body: dict[str, Any], params: dict[str, str] | None = None) -> tuple[dict[str, Any] | None, JSONResponse | None]`

### `_record_session(uid: str, token: str, provider: str, model: str, expires_at: str) -> None`

### `async _persist_session(uid: str, token: str, provider: str, model: str, expires_at: str) -> None`

### `_record_usage(uid: str, report: UsageReport, input_tokens: int, output_tokens: int, cached_tokens: int, total_tokens: int, cost: float) -> None`

### `_usage_cost(report: UsageReport) -> float`

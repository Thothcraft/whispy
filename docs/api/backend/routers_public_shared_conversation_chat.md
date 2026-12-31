# `routers.public_shared_conversation_chat`

<small>`routers/public_shared_conversation_chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/public_shared_conversation_chat.py)</small>

Gateway-only chat over a server-resolved public shared conversation.

**`PUBLIC_SHARED_CONVERSATION_CHAT_MODE_ENV_VAR`** = `'PUBLIC_SHARED_CONVERSATION_CHAT_MODE'`

**`FRONTEND_AUDIENCE_ENV_VAR`** = `'PUBLIC_SHARED_CONVERSATION_CHAT_FRONTEND_AUDIENCE'`

**`FRONTEND_INVOKER_SA_ENV_VAR`** = `'PUBLIC_SHARED_CONVERSATION_CHAT_FRONTEND_INVOKER_SA'`

**`OPAQUE_SUBJECT_HEADER`** = `'X-Omi-Public-Chat-Subject'`

**`USER_TOKEN_HEADER`** = `'X-Omi-User-Id-Token'`

**`_OPAQUE_SUBJECT_PATTERN`** = `re.compile('^[0-9a-f]{64}$')`

**`_MAX_TRANSCRIPT_CHARS`** = `24000`

**`_MAX_REQUEST_BODY_BYTES`** = `80 * 1024`

**`_OPAQUE_SUBJECT_STATE_ATTR`** = `'public_shared_chat_opaque_subject'`

**`_RATE_LIMIT_STATE_ATTR`** = `'public_shared_chat_rate_limit_checked'`

**`_SIGNED_UID_STATE_ATTR`** = `'public_shared_chat_signed_uid'`

**`PUBLIC_SHARED_CHAT_OUTCOMES`** = `Counter('public_shared_conversation_chat_outcomes_total', 'Bounded outcomes of public shared conversation questions', ['`


## class `_BoundedSharedChatRoute(APIRoute)` *(internal)*

Bound this route's ASGI body stream before FastAPI parses JSON.

### `async handle(self, scope: Scope, receive: Receive, send: Send) -> None`

### `get_route_handler(self)`

## Functions

### `require_trusted_frontend_subject(request: Request) -> str`

Authenticate the frontend service and return its opaque per-IP subject.

Required caller contract:
- Google OIDC bearer token with the configured, route-scoped audience.
- Exact configured frontend service-account email.
- ``X-Omi-Public-Chat-Subject`` containing a 64-character lowercase hex
  HMAC-SHA-256 of the client IP under a frontend-only rotation key.

The backend intentionally never reads X-Forwarded-For or another public IP
header. The authenticated service is the only authority for this opaque
rate-limit subject; neither the raw IP nor the subject is logged.

### `async public_shared_conversation_chat(request: Request, data: SharedConversationChatRequest, opaque_subject: str = Depends(require_trusted_frontend_subject)) -> SharedConversationChatResponse | Response`

`@router.post('/v1/conversations/shared/chat', tags=['conversations'], response_model=SharedConversationChatResponse, include_in_schema=False)`

## Internal functions

### `_rate_limited_response(exc: PublicSharedChatRateLimited) -> JSONResponse`

### `_route_http_exception(status_code: int, detail: str, *, headers: Mapping[str, str] | None = None) -> HTTPException`

### `async _trusted_frontend_subject_for_preparse(request: Request) -> str`

### `async _enforce_public_shared_chat_rate_limit(request: Request, opaque_subject: str) -> None`

### `_gateway_mode_enabled() -> bool`

### `_gateway_messages(request: SharedConversationChatRequest, conversation: object) -> list[dict[str, str]]`

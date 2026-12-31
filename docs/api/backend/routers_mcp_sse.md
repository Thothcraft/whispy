# `routers.mcp_sse`

<small>`routers/mcp_sse.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/mcp_sse.py)</small>

Hosted MCP Server via Streamable HTTP Transport

Thin FastAPI surface for the hosted MCP server. The canonical endpoint is
``/v1/mcp``; ``/v1/mcp/`` is the same canonical route (no slash redirect) and
``/v1/mcp/sse`` remains a permanent alias for released clients.
Protocol dispatch, tools, auth, OAuth, and discovery documents live under
``utils/mcp_server/`` — this module only binds routes and re-exports the
public seams existing tests and integrations rely on.

## Functions

### `async mcp_streamable_http(request: Request, authorization: Optional[str] = Header(None, alias='Authorization'), mcp_session_id: Optional[str] = Header(None, alias='Mcp-Session-Id'), accept: Optional[str] = Header(None, alias='Accept'))`

`@router.post('/v1/mcp', tags=['mcp'], response_class=Response)` `@router.post('/v1/mcp/', tags=['mcp'], response_class=Response, include_in_schema=False)` `@router.post('/v1/mcp/sse', tags=['mcp'], response_class=Response)`

Streamable HTTP Transport endpoint for MCP clients.

Canonical path ``/v1/mcp`` and permanent alias ``/v1/mcp/sse`` share one
stateless implementation in ``utils.mcp_server.transport``.

### `mcp_sse_get(authorization: Optional[str] = Header(None, alias='Authorization'), mcp_session_id: Optional[str] = Header(None, alias='Mcp-Session-Id'))`

`@router.get('/v1/mcp', tags=['mcp'], response_class=Response)` `@router.get('/v1/mcp/', tags=['mcp'], response_class=Response, include_in_schema=False)` `@router.get('/v1/mcp/sse', tags=['mcp'], response_class=Response)`

GET on the Streamable HTTP endpoint: this server offers no server-initiated
stream, so it answers 405 (``Allow: POST, HEAD, DELETE``) on both paths.

### `mcp_sse_head(request: Request, authorization: Optional[str] = Header(None, alias='Authorization'))`

`@router.head('/v1/mcp', tags=['mcp'], response_class=Response)` `@router.head('/v1/mcp/', tags=['mcp'], response_class=Response, include_in_schema=False)` `@router.head('/v1/mcp/sse', tags=['mcp'], response_class=Response)`

### `mcp_delete_session(request: Request, mcp_session_id: Optional[str] = Header(None, alias='Mcp-Session-Id'), authorization: Optional[str] = Header(None, alias='Authorization'))`

`@router.delete('/v1/mcp', tags=['mcp'], response_class=Response)` `@router.delete('/v1/mcp/', tags=['mcp'], response_class=Response, include_in_schema=False)` `@router.delete('/v1/mcp/sse', tags=['mcp'], response_class=Response)`

Delete/terminate an MCP session (stateless: always 204 when authed).

### `oauth_protected_resource_metadata(request: Request)`

`@router.get('/.well-known/oauth-protected-resource', tags=['mcp'])` `@router.get('/.well-known/oauth-protected-resource/v1/mcp', tags=['mcp'])` `@router.get('/.well-known/oauth-protected-resource/v1/mcp/sse', tags=['mcp'])`

Per-path RFC 9728 document: the unqualified root keeps describing the
legacy ``/v1/mcp/sse`` resource until canonical OAuth clients roll out.

### `oauth_protected_resource_metadata_head()`

`@router.head('/.well-known/oauth-protected-resource', tags=['mcp'])` `@router.head('/.well-known/oauth-protected-resource/v1/mcp', tags=['mcp'])` `@router.head('/.well-known/oauth-protected-resource/v1/mcp/sse', tags=['mcp'])`

### `oauth_authorization_server_metadata()`

`@router.get('/.well-known/oauth-authorization-server', tags=['mcp'])`

### `oauth_authorization_server_metadata_head()`

`@router.head('/.well-known/oauth-authorization-server', tags=['mcp'])`

### `openai_apps_challenge()`

`@router.get('/.well-known/openai-apps-challenge', tags=['mcp'])`

### `async mcp_authorize(request: Request, response_type: str, client_id: str, redirect_uri: str, resource: Optional[str] = None, state: Optional[str] = None, scope: Optional[str] = None, code_challenge: Optional[str] = None, code_challenge_method: Optional[str] = None)`

`@router.get('/authorize', response_class=HTMLResponse, tags=['mcp'])`

OAuth authorize endpoint.

### `async mcp_authorize_consent(response_type: str = Form(...), client_id: str = Form(...), redirect_uri: str = Form(...), resource: Optional[str] = Form(None), firebase_id_token: str = Form(...), state: Optional[str] = Form(None), scope: Optional[str] = Form(None), code_challenge: Optional[str] = Form(None), code_challenge_method: Optional[str] = Form(None))`

`@router.post('/authorize', tags=['mcp'], response_model=McpAuthorizeConsentResponse)`

### `async mcp_token(request: Request)`

`@router.post('/token', tags=['mcp'], response_model=McpTokenResponse)`

OAuth token endpoint.

### `mcp_sse_info(request: Request)`

`@router.get('/v1/mcp/sse/info', tags=['mcp'], response_model=McpSseInfoResponse)`

Get information about the hosted MCP server.

## Internal functions

### `_path_kind(request: Request) -> str`

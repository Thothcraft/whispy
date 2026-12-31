# `utils.mcp_server.oauth`

<small>`utils/mcp_server/oauth.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/oauth.py)</small>

OAuth authorize/token endpoint logic for the hosted MCP server.

Route functions in ``routers/mcp_sse.py`` delegate here so the OAuth surface
stays identical on the canonical and legacy endpoints.

**`BASE_DIR`** = `os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))`

**`TOKEN_RESPONSE_HEADERS`** = `{'Cache-Control': 'no-store', 'Pragma': 'no-cache'}`

**`_REDIRECT_OWNED_PARAMS`** = `{'code', 'error', 'error_description', 'error_uri', 'iss', 'state'}`


## class `McpSseAuthMethodResponse(BaseModel)`

- **`header`** = `Optional[str]`
- **`format`** = `Optional[str]`
- **`authorization_endpoint`** = `Optional[str]`
- **`token_endpoint`** = `Optional[str]`
- **`resource`** = `Optional[str]`
- **`scopes`** = `List[str]`

## class `McpSseAuthenticationResponse(BaseModel)`

- **`methods`** = `List[str]`
- **`api_key`** = `McpSseAuthMethodResponse`
- **`oauth2`** = `McpSseAuthMethodResponse`

## class `McpSseInstructionsResponse(BaseModel)`

- **`step1`** = `str`
- **`step2`** = `str`
- **`step3`** = `str`

## class `McpSseInfoResponse(BaseModel)`

- **`endpoint`** = `str`
- **`transport`** = `str`
- **`protocol_version`** = `str`
- **`authentication`** = `McpSseAuthenticationResponse`
- **`instructions`** = `McpSseInstructionsResponse`

## class `McpAuthorizeConsentResponse(BaseModel)`

- **`redirect_uri`** = `str`

## class `McpTokenResponse(BaseModel)`

- **`access_token`** = `str`
- **`refresh_token`** = `str`
- **`token_type`** = `str`
- **`expires_in`** = `int`
- **`scope`** = `str`

## class `_AuthorizeRequestError(ValueError)` *(internal)*

Authorize-request failure that knows whether an RFC 9207 error redirect
is safe: only once the client AND its redirect URI are both validated may
the error be sent to the client's redirect URI. Unknown clients and
redirect mismatches always get a JSON error — never a redirect.

### `__init__(self, description: str, *, error: str = 'invalid_request', redirect_allowed: bool = False)`

## Functions

### `async get_token_request_data(request: Request) -> Dict[str, Any]`

### `async mcp_authorize(request: Request, response_type: str, client_id: str, redirect_uri: str, resource: Optional[str] = None, state: Optional[str] = None, scope: Optional[str] = None, code_challenge: Optional[str] = None, code_challenge_method: Optional[str] = None)`

OAuth authorize endpoint: render the consent page after request validation.

### `async mcp_authorize_consent(response_type: str, client_id: str, redirect_uri: str, resource: Optional[str], firebase_id_token: str, state: Optional[str], scope: Optional[str], code_challenge: Optional[str], code_challenge_method: Optional[str])`

### `async mcp_token(request: Request)`

OAuth token endpoint.

## Internal functions

### `_oauth_error(error: str, description: str, status_code: int = 400) -> JSONResponse`

### `_oauth_temporarily_unavailable() -> JSONResponse`

### `_oauth_cimd_saturated() -> JSONResponse`

### `_client_lookup_executor(client_id: Any)`

URL-form (CIMD) client ids fetch remote metadata: their lookups run on
the dedicated bounded ``cimd_executor`` — never the db or anyio pools.

### `_url_form_rate_limit_key(client_id: Any) -> str`

Bucket URL-form client_ids by the normalized CIMD host the metadata
document would be fetched from: ``parse_metadata_url`` lowercases and
IDNA-encodes it, so one host shares a bucket across paths and case. The
connection peer is the load balancer and forwarding headers are untrusted
by design, so neither can key this limiter. A malformed URL-form id maps
to one shared ``invalid`` bucket so garbage ids cannot mint unbounded
distinct limiter keys.

### `async _enforce_url_form_rate_limit(client_id: Any) -> None`

Per-CIMD-host limiter for unauthenticated URL-form client_id lookups —
each one can cost a bounded outbound fetch, so the budget sits before it.
A generous global bucket is checked first as a fleet-wide backstop.

### `_effective_resource(resource: Optional[str]) -> str`

### `_validate_authorize_request(response_type: str, client_id: str, redirect_uri: str, resource: str, scope: Optional[str], code_challenge: Optional[str], code_challenge_method: Optional[str]) -> Tuple[Dict[str, Any], List[str]]`

### `_redirect_with_params(redirect_uri: str, params: Dict[str, str]) -> str`

### `_redirect_with_code(redirect_uri: str, code: str, state: Optional[str]) -> str`

### `_redirect_with_error(redirect_uri: str, error: str, description: str, state: Optional[str]) -> str`

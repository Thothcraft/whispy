# `routers.auth`

<small>`routers/auth.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/auth.py)</small>

**`_LOOPBACK_HOSTNAMES`** = `{'localhost', '127.0.0.1', '::1'}`

**`_DEFAULT_MOBILE_REDIRECT`** = `'omi://auth/callback'`

**`_FORBIDDEN_REDIRECT_SCHEMES`** = `{'https', 'javascript', 'data', 'vbscript', 'file', 'blob', 'filesystem', 'about'}`

**`_ASCII_LETTERS`** = `frozenset('abcdefghijklmnopqrstuvwxyz')`

**`_ASCII_ALNUM`** = `_ASCII_LETTERS | frozenset('0123456789')`

**`_PKCE_ALLOWED_CHARS`** = `_ASCII_ALNUM | frozenset('ABCDEFGHIJKLMNOPQRSTUVWXYZ-._~')`

**`_PKCE_MIN_LENGTH`** = `43`

**`_PKCE_MAX_LENGTH`** = `128`

**`_OAUTH_ERROR_CODES`** = `{'access_denied', 'invalid_request', 'invalid_scope', 'unauthorized_client', 'unsupported_response_type', 'server_error'`

**`_LOCAL_DEV_AUTH_EMULATOR_ENV`** = `'FIREBASE_AUTH_EMULATOR_HOST'`


## Functions

### `async auth_authorize(request: Request, provider: str, redirect_uri: str, state: Optional[str] = None, code_challenge: Optional[str] = None, code_challenge_method: Optional[str] = None)`

`@router.get('/authorize')`

User authentication authorization endpoint for the main Omi app
Supports both initial sign-in and account linking flows

### `async auth_callback_google(request: Request, code: Optional[str] = None, state: Optional[str] = None, error: Optional[str] = None)`

`@router.get('/callback/google')`

Google authentication callback handler (GET method)

### `async auth_callback_apple_post(request: Request, code: str = Form(...), state: str = Form(...), error: Optional[str] = Form(None), user: Optional[str] = Form(None))`

`@router.post('/callback/apple')`

Apple authentication callback handler (POST method)
Apple uses form_post response_mode, so we need a separate POST endpoint.
Apple's id_token carries no name, so the ``user`` form field (sent only on the
first authorization) is the sole source of the user's name — capture it here.

### `async auth_token(request: Request, grant_type: str = Form(...), code: str = Form(...), redirect_uri: str = Form(...), use_custom_token: bool = Form(False), code_verifier: Optional[str] = Form(None))`

`@router.post('/token')`

Exchange auth code for OAuth credentials
Used for both initial sign-in and account linking flows

Args:
    use_custom_token: If True, also generate Firebase custom token (default: True)

### `local_dev_auth_enabled() -> bool`

True only when this process is bound to a local Firebase Auth emulator.

### `async local_dev_custom_token(uid: str = Form('local-dev-user'), email: Optional[str] = Form(None))`

`@router.post('/local-dev/custom-token')`

Mint a Firebase custom token against the local Auth emulator.

Local-development only. Returns the same `custom_token` shape the OAuth
token-exchange path returns, so the client reuses one sign-in code path.

## Internal functions

### `_validate_redirect_uri(redirect_uri: str) -> None`

Reject redirect URIs that could deliver the OAuth code to an attacker.

Allow:

* **Custom app schemes** (``omi://``, ``omi-computer://``,
  ``omi-computer-dev://``, ``omi-fix-rewind://``, ``com.omi.app://``,
  etc.). The Omi mobile app, the macOS desktop app, and per-bundle
  developer test builds register their own URL schemes with the OS
  via ``CFBundleURLSchemes`` / Android intent filters; this is the
  standard native-app OAuth callback mechanism per RFC 8252.

* **HTTP loopback** (``http://localhost[:PORT]/...``,
  ``http://127.0.0.1[:PORT]/...``, ``http://[::1][:PORT]/...``) for the
  CLI's loopback callback server.

Reject:

* **https://** and any other web-fetchable scheme — they could exfiltrate
  the auth code off-device.
* **http://** to anything other than loopback.
* Browser-executable schemes (``javascript:``, ``data:``, etc.).
* Empty / unparseable input.

Security note: the auth ``code`` is a one-time secret. If we accepted
arbitrary URLs, an attacker who induced a user to start a flow could
harvest the code at their own host. Restricting to native-app custom
schemes + loopback is the RFC 8252 §7 mitigation.

### `_is_valid_scheme(scheme: str) -> bool`

RFC 3986 scheme validity check: ASCII ALPHA, then ASCII ALPHA/DIGIT/+/-/.

We deliberately use explicit ASCII sets instead of ``str.isalpha`` /
``str.isalnum`` — those are Unicode-aware and would happily accept
non-ASCII letters (``ñ``, ``й``, etc.) that RFC 3986 forbids in scheme names.

### `_is_valid_pkce_value(value: str) -> bool`

### `_validate_pkce_challenge(code_challenge: Optional[str], code_challenge_method: Optional[str]) -> str`

### `_code_challenge_for_verifier(code_verifier: str) -> str`

### `_verify_pkce_code_verifier(code_verifier: Optional[str], expected_code_challenge: Optional[str], code_challenge_method: Optional[str]) -> None`

### `_auth_code_data_from_session(oauth_credentials: str, redirect_uri: str, session_data: Dict[str, Any]) -> str`

### `_valid_referral_code_from_request(request: Request) -> Optional[str]`

### `_auth_flow_id_from_state(state: Optional[str]) -> str`

### `_redirect_scheme(redirect_uri: Optional[str]) -> str`

### `_build_callback_redirect_url(redirect_uri: str, code: str, state: Optional[str]) -> str`

Append the one-time callback parameters without losing a URI fragment.

The value is rendered into the callback page's native link as well as used
by its automatic navigation. Rendering it in the HTML keeps the manual
fallback usable when a mobile browser blocks inline JavaScript or automatic
custom-scheme navigation.

### `_failure_class(error: Optional[object]) -> str`

### `_bounded_provider_error(error: str) -> str`

### `_log_auth_event(*, provider: Optional[str], stage: str, outcome: str, auth_flow_id: Optional[str] = None, failure_class: str = 'none', status_code: Optional[int] = None, redirect_scheme: Optional[str] = None, duration_seconds: Optional[float] = None, request: Optional[Request] = None) -> None`

### `_parse_apple_user_name(user_json: Optional[str]) -> Optional[str]`

Apple includes the user's name in the ``user`` form field ONLY on the very
first authorization (JSON: ``{"name": {"firstName", "lastName"}, ...}``).
Parse it into a display name; return None when absent or unparseable.

### `async _google_auth_redirect(session_id: str)`

Redirect to Google OAuth for authentication

### `async _apple_auth_redirect(session_id: str)`

Redirect to Apple OAuth for authentication

### `async _exchange_provider_code_for_oauth_credentials(provider: str, code: str, session_data: Dict[str, Any]) -> str`

Exchange provider-specific code for OAuth credentials

### `async _exchange_google_code_for_oauth_credentials(code: str, session_data: Dict[str, Any]) -> str`

Exchange Google authorization code for Google OAuth tokens

### `async _exchange_apple_code_for_oauth_credentials(code: str, session_data: Dict[str, Any]) -> str`

Exchange Apple authorization code for Apple OAuth tokens

### `async _generate_custom_token(provider: str, id_token: str, access_token: Optional[str] = None, display_name: Optional[str] = None, referral_code: Optional[str] = None) -> str`

Generate Firebase custom token by signing in with OAuth credentials
This ensures we get the same Firebase UID that client-side auth would create
Works with any bundle ID - perfect for multiple developers

### `_generate_apple_client_secret(client_id: str, team_id: str, key_id: str, private_key_content: str) -> str`

Generate Apple client secret JWT as per Apple's requirements
https://developer.apple.com/documentation/signinwithapplerestapi/generate_and_validate_tokens

### `async _verify_apple_id_token(id_token: str, client_id: str) -> Dict[str, Any]`

Verify Apple ID token and extract user information

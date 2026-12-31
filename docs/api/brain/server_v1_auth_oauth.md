# `server.v1.auth_oauth`

<small>`server/v1/auth_oauth.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/auth_oauth.py)</small>

Desktop sign-in broker — the omi-contract endpoints the desktop app uses.

The desktop (Electron) runs a system-browser OAuth flow:

1. ``GET /v1/auth/authorize`` — validates the loopback redirect + PKCE
   challenge, then 302s to Google's consent screen. Brain's own callback
   URI is the one registered on the thothcraft OAuth client.
2. ``GET /v1/auth/callback`` (and the already-registered alias
   ``GET /v1/integrations/google/callback``) — exchanges the Google code
   server-side (client_secret stays on Brain), verifies the Google
   ``id_token``, then serves an HTML page that navigates the browser to
   the desktop's loopback ``{redirect_uri}?code=<auth code>&state=…``.
   The auth code is a short-lived HMAC-signed blob carrying the Google
   id_token and the flow's PKCE challenge — self-contained, no storage.
3. ``POST /v1/auth/token`` (form) — verifies the auth code signature and
   the PKCE verifier, then returns ``{id_token, access_token, …}``.
   The renderer completes Firebase sign-in client-side via
   ``GoogleAuthProvider.credential(id_token)``.

Required env: ``GOOGLE_OAUTH_CLIENT_ID`` + ``GOOGLE_OAUTH_CLIENT_SECRET``
(the thothcraft web OAuth client). ``GOOGLE_OAUTH_REDIRECT_URI`` defaults
to the registered ``/v1/integrations/google/callback`` path.

**`GOOGLE_AUTHORIZE`** = `'https://accounts.google.com/o/oauth2/v2/auth'`

**`GOOGLE_TOKEN`** = `'https://oauth2.googleapis.com/token'`

**`DEFAULT_CALLBACK`** = `'https://api.thothcraft.com/v1/integrations/google/callback'`

**`AUTH_STATE_TTL_S`** = `600`

**`AUTH_CODE_TTL_S`** = `120`

**`_PKCE_RE`** = `re.compile('^[A-Za-z0-9\\-._~]{43,128}$')`

**`_LOOPBACK_RE`** = `re.compile('^http://(127\\.0\\.0\\.1|localhost)(:\\d+)?/')`


## Functions

### `authorize(provider: str = Query(...), redirect_uri: str = Query(...), state: str = Query(...), code_challenge: str = Query(...), code_challenge_method: str = Query('S256'))`

`@router.get('/auth/authorize')`

Desktop → Brain → Google. Validates the flow then 302s to consent.

### `auth_callback(code: Optional[str] = None, state: Optional[str] = None, error: Optional[str] = None)`

`@router.get('/auth/callback', include_in_schema=False)`

### `integrations_callback(code: Optional[str] = None, state: Optional[str] = None, error: Optional[str] = None)`

`@router.get('/integrations/google/callback', include_in_schema=False)`

Alias on the URI already registered with the OAuth client. Auth-flow
states are signed blobs; anything else isn't ours → 404.

### `google_web_signin(response: Response, id_token: str = Form(''), code: str = Form(''), code_verifier: str = Form(''))`

`@router.post('/auth/google')`

Web sign-in (thothHUB): accepts either a Google ``id_token`` (from
Google Identity Services) or the broker ``code`` + ``code_verifier``
returned to the web redirect_uri. We verify it, upsert the local user
by email and issue the same session artifacts as the retired password
login (HttpOnly session cookie + bearer token). Google is the only
sign-in path — independent account registration was removed.

### `token_exchange(grant_type: str = Form(...), code: str = Form(...), redirect_uri: str = Form(''), code_verifier: str = Form(''), use_custom_token: str = Form(''))`

`@router.post('/auth/token')`

Verify the auth code + PKCE verifier, hand back the Google id_token.
The desktop completes Firebase sign-in client-side via
``GoogleAuthProvider.credential(id_token)``.

## Internal functions

### `_b64(data: bytes) -> str`

### `_unb64(s: str) -> bytes`

### `_unquote(value: str) -> str`

### `_client_id() -> str`

### `_client_secret() -> str`

### `_callback_uri() -> str`

### `_sign(payload: Dict[str, Any]) -> str`

b64(json).b64(hmac) — self-contained signed blob for OAuth state/code.

### `_unsign(blob: str) -> Optional[Dict[str, Any]]`

### `_callback_page(target: str, title: str, body: str) -> str`

HTML handed to the browser after the Brain-side callback. JS navigates
to the desktop's loopback listener; the text is the no-JS fallback.

### `_error_response(message: str) -> JSONResponse`

### `_finish_callback(code: str, flow: Dict[str, Any]) -> str`

Exchange the Google code → verify id_token → mint the desktop-facing
auth code. Returns the loopback target URL the browser should open.

### `_callback_impl(code: Optional[str], state: Optional[str], error: Optional[str]) -> HTMLResponse`

### `_verify_google_id_token(id_token: str) -> Dict[str, Any]`

### `_web_redirect_allowed(redirect_uri: str) -> bool`

Web sign-in targets: the hub origin(s) from GOOGLE_WEB_REDIRECT_URIS
(comma-separated allowlist, e.g. 'https://hub.thothcraft.com') plus
localhost dev. Unlike Google's own redirect URIs these are browser
navigation targets, so they don't need Google-console registration.

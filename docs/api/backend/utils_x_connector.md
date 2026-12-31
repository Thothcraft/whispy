# `utils.x_connector`

<small>`utils/x_connector.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/x_connector.py)</small>

X (Twitter) connector: OAuth2 + incremental ingest with a RapidAPI fallback.

Design (see also database/x_posts.py):
  * Connect via the official X API using OAuth2 Authorization Code + PKCE. Tokens
    (incl. the offline.access refresh token) are stored server-side per user.
  * Sync pulls the user's recent tweets + bookmarks via X API v2, stores every
    post RAW under users/{uid}/x_posts, then runs Omi's memory extraction +
    Pinecone indexing over the new posts so they integrate with chat/RAG/persona.
  * If there is no usable token (not connected, refresh failed, or the API
    rate-limits / errors), we fall back to the existing RapidAPI handle-based
    timeline fetch for the user's PUBLIC tweets. Same downstream pipeline.

Required env (X developer app — confidential client):
  X_OAUTH_CLIENT_ID, X_OAUTH_CLIENT_SECRET, X_OAUTH_REDIRECT_URI
  (optional) X_OAUTH_SCOPES — defaults to the read scopes + offline.access.

**`INTEGRATION_KEY`** = `'x'`

**`X_CLIENT_ID`** = `os.getenv('X_OAUTH_CLIENT_ID')`

**`X_CLIENT_SECRET`** = `os.getenv('X_OAUTH_CLIENT_SECRET')`

**`X_REDIRECT_URI`** = `os.getenv('X_OAUTH_REDIRECT_URI')`

**`X_SCOPES`** = `os.getenv('X_OAUTH_SCOPES', 'tweet.read users.read bookmark.read like.read offline.access')`

**`AUTHORIZE_URL`** = `'https://x.com/i/oauth2/authorize'`

**`TOKEN_URL`** = `'https://api.x.com/2/oauth2/token'`

**`API_BASE`** = `'https://api.x.com/2'`

**`OAUTH_STATE_TTL`** = `600`

**`_STATE_PREFIX`** = `'x_oauth_state:'`

**`_REGISTRY_COLLECTION`** = `'x_connector_users'`

**`_SYNC_JOB_USER_SPACING_SEC`** = `1.5`

**`MAX_TWEET_PAGES`** = `4`

**`MAX_BOOKMARK_PAGES`** = `2`

**`MEMORY_BATCH_CHARS`** = `8000`

**`MAX_PENDING_MEMORY_EXTRACTION_POSTS`** = `200`

**`_ALLOWED_REDIRECT_SCHEMES`** = `frozenset({'omi', 'omi-computer', 'omi-computer-dev', 'http', 'https'})`

**`_MAX_REDIRECT_URL_LEN`** = `2048`


## Functions

### `is_oauth_configured() -> bool`

### `sanitize_redirect_url(url: Optional[str]) -> Optional[str]`

Return *url* if it is a safe post-OAuth redirect target, else ``None``.

The URL round-trips through Redis as a ``\n``-delimited state field, so it
must also be free of CR/LF/control characters — a newline there would
desynchronize state unpacking.

### `build_authorize_url(uid: str, success_redirect_url: Optional[str] = None) -> str`

Create the X authorize URL and stash the PKCE verifier + uid in Redis,
keyed by the opaque `state` we hand to X.

### `consume_oauth_state(state: str) -> Optional[Dict[str, str]]`

### `async exchange_code(code: str, verifier: str) -> Dict`

### `async get_valid_access_token(uid: str) -> Optional[str]`

Return a non-expired access token, refreshing if needed. None if not
connected or refresh is impossible.

### `async fetch_me(token: str) -> Dict`

### `async fetch_tweets(token: str, x_user_id: str, since_id: Optional[str]) -> List[Dict]`

### `async fetch_bookmarks(token: str, x_user_id: str) -> List[Dict]`

### `async sync_x_for_user(uid: str, *, background_flex: Optional[PromotionFlexRunRouter] = None) -> Dict`

Pull new X posts, store raw, extract memories. Returns a summary dict.

### `connection_status(uid: str) -> Dict`

### `disconnect(uid: str) -> None`

### `async run_x_sync_job(*, job_started_at: Optional[float] = None) -> Dict`

Incrementally sync every connected X user. Errors are isolated per user;
a slow/failed account never blocks the others.

The summary always includes ``failed`` and ``errors``. Global listing
failures populate ``errors`` so the Cloud Run entrypoint can exit non-zero
instead of looking healthy to Scheduler (#9298 / #11183).

### `raise_if_x_sync_job_failed(summary: Dict) -> None`

Fail the Cloud Run Job when the scheduled sync contract could not complete.

Mirrors the retired memory-maintenance-job exit contract: inspect the
summary and raise so Scheduler / Cloud Run show a failed execution instead
of a silent healthy no-op.

## Internal functions

### `_gen_pkce() -> Tuple[str, str]`

### `_basic_auth_header() -> Dict[str, str]`

### `async _refresh(refresh_token: str) -> Dict`

### `_store_tokens(uid: str, token_resp: Dict, handle: Optional[str] = None, x_user_id: Optional[str] = None)`

### `_register_user(uid: str) -> None`

### `_unregister_user(uid: str) -> None`

### `async _api_get(token: str, path: str, params: Dict) -> Dict`

### `_tweet_to_post(t: Dict, kind: str) -> Dict`

### `async _fetch_paged(token: str, path: str, kind: str, max_pages: int, extra: Dict) -> List[Dict]`

### `_extract_and_index(uid: str, posts: List[Dict], *, llm: Optional[Any] = None, result_guard: Optional[Callable[[], None]] = None) -> int`

Run memory extraction over the given posts (grouped into chunks) and
vector-index the resulting memories. Returns memories created.

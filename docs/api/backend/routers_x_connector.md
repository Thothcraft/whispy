# `routers.x_connector`

<small>`routers/x_connector.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/x_connector.py)</small>

X (Twitter) connector routes.

Connect flow (backend-mediated OAuth2 + PKCE, mirrors the existing integrations):
  1. Desktop GET /v1/x/oauth-url?success_redirect_url=<app deep link>
       -> { auth_url }. App opens auth_url in the system browser.
  2. X redirects to GET /v2/integrations/x/callback?code&state
       -> backend exchanges the code, stores tokens, kicks off the first sync,
          and returns an HTML page that redirects to the app's deep link.
  3. Desktop polls GET /v1/x/connection-status until connected.

The desktop passes its own URL scheme as success_redirect_url, so dev
(omi-computer-dev://) and prod (omi://) builds each get redirected back to
themselves without the backend needing to know which is calling.

**`DEFAULT_DEEP_LINK`** = `'omi://x/callback'`

**`X_POST_KINDS`** = `(x_posts_db.KIND_TWEET, x_posts_db.KIND_BOOKMARK, x_posts_db.KIND_LIKE)`


## class `OAuthUrlResponse(BaseModel)`

- **`success`** = `bool`
- **`auth_url`** = `Optional[str]`
- **`error`** = `Optional[str]`

## class `XConnectionStatusResponse(BaseModel)`

X integration connection status for the current user.

- **`success`** = `bool`
- **`connected`** = `bool`
- **`handle`** = `Optional[str]`
- **`post_count`** = `int`
- **`memory_count`** = `int`
- **`syncing`** = `bool`
- **`last_synced_at`** = `Optional[str]`
- **`last_sync_source`** = `Optional[str]`

## class `XSyncResponse(BaseModel)`

Outcome of an X posts sync.

- **`success`** = `bool`
- **`source`** = `Optional[str]`
- **`new_posts`** = `int`
- **`memories_created`** = `int`
- **`error`** = `Optional[str]`

## class `XDisconnectResponse(BaseModel)`

Ack for disconnecting the X integration.

- **`success`** = `bool`

## class `XPostsResponse(BaseModel)`

List of the user's synced X posts.

- **`posts`** = `List[Dict[str, Any]]`

## Functions

### `x_oauth_url(success_redirect_url: Optional[str] = Query(None), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/x/oauth-url', response_model=OAuthUrlResponse, tags=['x'])`

### `async x_oauth_callback(request: Request, code: Optional[str] = Query(None), state: Optional[str] = Query(None), error: Optional[str] = Query(None))`

`@router.get('/v1/x/oauth/callback', response_class=HTMLResponse, tags=['x'])`

### `x_connection_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/x/connection-status', tags=['x'], response_model=XConnectionStatusResponse)`

### `list_x_posts(kind: Optional[str] = Query(None, description="Filter by kind: 'tweet', 'bookmark', or 'like'"), limit: int = Query(100, ge=1, le=500, description='Maximum number of posts to return'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/x/posts', tags=['x'], response_model=XPostsResponse)`

List the user's synced X posts, newest first.

The connector stores every synced post under the user's account and mines memories
from them, but there was no endpoint to read the raw posts back. Supports an optional
kind filter ('tweet', 'bookmark', 'like') and a bounded limit.

### `async x_sync(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/x/sync', tags=['x'], response_model=XSyncResponse)`

### `x_disconnect(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/x/disconnect', tags=['x'], response_model=XDisconnectResponse)`

## Internal functions

### `_redirect_html(deep_link: str, ok: bool, message: str) -> HTMLResponse`

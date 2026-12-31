# `routers.oauth`

<small>`routers/oauth.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/oauth.py)</small>

**`BASE_DIR`** = `os.path.dirname(os.path.dirname(os.path.abspath(__file__)))`

**`OAUTH_CSRF_COOKIE_NAME`** = `'omi_oauth_csrf'`


## class `OAuthTokenResponse(BaseModel)`

OAuth token-exchange response for app integrations.

- **`uid`** = `str`
- **`redirect_url`** = `str`
- **`state`** = `Optional[str]`

## Functions

### `oauth_authorize(request: Request, app_id: str, state: Optional[str] = None)`

`@router.get('/v1/oauth/authorize', response_class=HTMLResponse)`

### `async oauth_token(firebase_id_token: str = Form(...), app_id: str = Form(...), state: Optional[str] = Form(None), csrf_token: str = Form(...), oauth_csrf_cookie: Optional[str] = Cookie(default=None, alias=OAUTH_CSRF_COOKIE_NAME))`

`@router.post('/v1/oauth/token', response_model=OAuthTokenResponse)`

## Internal functions

### `_setup_completed_from_payload(payload: object) -> bool`

Read `is_setup_completed` from a third-party setup_completed_url body.

Mirrors `routers.apps._setup_completed_from_response`: the body is
developer-controlled, so a JSON scalar or array is as likely as the documented
object. Anything that is not an object carrying a truthy `is_setup_completed`
means setup is not completed. A non-JSON body still raises ValueError out of
`res.json()` and is answered with the 503 below.

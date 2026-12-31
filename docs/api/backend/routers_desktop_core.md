# `routers.desktop_core`

<small>`routers/desktop_core.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_core.py)</small>

**`DESKTOP_BACKEND_VERSION`** = `'0.1.0'`

**`DESKTOP_BACKEND_SERVICE`** = `'omi-desktop-backend'`

**`CHAT_CONTRACT_VERSION`** = `'1'`


## Functions

### `health_response() -> dict[str, str | None]`

### `redis_readiness_response(configured: bool, probe: bool | Exception | None) -> tuple[int, dict[str, object]]`

### `health_check() -> dict[str, str | None]`

`@router.get('/')` `@router.get('/health')`

### `async readiness_check() -> JSONResponse`

`@router.get('/ready')`

### `get_api_keys(_: str = Depends(get_current_user_uid)) -> dict[str, str]`

`@router.get('/v1/config/api-keys')`

### `apple_domain_association() -> str`

`@router.get('/.well-known/apple-developer-domain-association.txt', response_class=PlainTextResponse)`

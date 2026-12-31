# `routers.static_map`

<small>`routers/static_map.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/static_map.py)</small>

Static map preview proxy — ``GET /v1/static-map``.

The app funnels every map preview through this route so the only Maps key stays
server-side and rendered images are shared across users via Redis
(see ``utils/static_map.py``). Auth keeps the route from becoming an open
image proxy on the project's key.

## Functions

### `async get_static_map(pins: str = Query(..., description="Pipe-separated 'lat,lng' pairs (max 50 after de-duplication)"), width: int = Query(..., ge=64, le=1280, description='Requested image width in px'), height: int = Query(..., ge=64, le=1280, description='Requested image height in px'), theme: Annotated[Literal['light', 'dark'], Query(description='Map colors to match the app; builds that send none get dark')] = 'dark', uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'static_map:get')))`

`@router.get('/v1/static-map')`

## Internal functions

### `_sanitize_static_map_error(exc: Exception, fallback: str) -> str`

Sanitize static map exception details while preserving debug logging.

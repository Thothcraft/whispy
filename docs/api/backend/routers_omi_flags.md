# `routers.omi_flags`

<small>`routers/omi_flags.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/omi_flags.py)</small>

Client feature flags resolved from the Omi flag store (replaces client PostHog `/flags` reads).

## class `ClientFlag(BaseModel)`

- **`key`** = `str`
- **`enabled`** = `bool`
- **`variant`** = `str | None`
- **`payload_json`** = `str | None`

## class `ClientFlagsResponse(BaseModel)`

- **`version`** = `int | None`
- **`flags`** = `list[ClientFlag]`

## Functions

### `client_flags(surface: Literal['macos', 'mobile', 'web-app', 'windows'] = Query(...), uid: str = Depends(get_current_user_uid)) -> ClientFlagsResponse`

`@router.get('/v1/flags', response_model=ClientFlagsResponse)`

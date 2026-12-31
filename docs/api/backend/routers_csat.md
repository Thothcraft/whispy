# `routers.csat`

<small>`routers/csat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/csat.py)</small>

## class `CsatConfigResponse(BaseModel)`

- **`enabled`** = `bool`
- **`title`** = `str`
- **`body`** = `str`
- **`thank_you_text`** = `str`
- **`refer_cta_text`** = `str`
- **`question_threshold`** = `int`
- **`comment_max_score`** = `int`
- **`revision`** = `int`

## class `CsatRatingReceipt(BaseModel)`

- **`id`** = `str`
- **`created`** = `bool`

## class `CsatRatingRequest(BaseModel)`

- **`platform`** = `str`
- **`app_version`** = `str`
- **`score`** = `int`
- **`comment`** = `Optional[str]`
- **`revision`** = `int`

## Functions

### `get_csat_config(platform: str = 'macos', uid: str = Depends(auth.get_current_user_uid)) -> CsatConfigResponse`

`@router.get('/v1/csat/config', response_model=CsatConfigResponse)`

### `submit_csat_rating(payload: CsatRatingRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/csat/ratings', response_model=CsatRatingReceipt, status_code=201)`

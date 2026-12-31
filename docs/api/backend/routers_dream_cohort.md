# `routers.dream_cohort`

<small>`routers/dream_cohort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/dream_cohort.py)</small>

Released client metadata hint; Dream eligibility is independent of channel.

## class `ReleaseChannel(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`release_channel`** = `Literal['testflight', 'app_store', 'dev']`
- **`app_build`** = `int | None`

## Functions

### `record_channel(body: ReleaseChannel, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/users/release-channel', status_code=204)`

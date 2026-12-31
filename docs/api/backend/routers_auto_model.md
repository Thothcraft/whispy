# `routers.auto_model`

<small>`routers/auto_model.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/auto_model.py)</small>

**`PROXY`** = `{'geminiFlashLive': 'gemini-3-5-flash', 'gptRealtime2': 'gpt-5'}`

**`QUALITY_WEIGHT`** = `0.65`

**`SPEED_WEIGHT`** = `0.35`

**`SPEED_CAP`** = `250.0`

**`TTL_SECONDS`** = `24 * 3600`

**`AA_URL`** = `'https://artificialanalysis.ai/api/v2/data/llms/models'`


## Functions

### `async auto_model_pick(uid: str = Depends(get_current_user_uid))`

`@router.get('/v1/auto/model-pick', response_model=AutoModelPick)`

Current best realtime-voice provider for 'Auto' users (daily-cached).

## Internal functions

### `_reset_cache() -> None`

Testing helper to clear cached model pick.

### `_score(quality: Any, speed: Any) -> Optional[float]`

### `async _fetch_and_score() -> Tuple[str, Dict[str, Any]]`

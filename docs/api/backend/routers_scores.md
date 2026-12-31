# `routers.scores`

<small>`routers/scores.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/scores.py)</small>

Scores — daily, weekly, and overall productivity scores computed from action items.

## Functions

### `get_daily_score(date: str | None = Query(None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/daily-score', tags=['scores'], response_model=DailyScore)`

### `get_scores(date: str | None = Query(None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/scores', tags=['scores'], response_model=Scores)`

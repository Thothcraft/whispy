# `routers.dream_report`

<small>`routers/dream_report.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/dream_report.py)</small>

Firebase-authenticated self-report and bounded manual pass for the caller only.

**`MANUAL_DEADLINE_SECONDS`** = `85`


## Functions

### `async get_runs(limit: int = Query(default=10, ge=1, le=20), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/dream/runs', response_model=DreamRunsResponse)`

### `async run_now(body: DreamRunRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/dream/runs', response_model=DreamRun)`

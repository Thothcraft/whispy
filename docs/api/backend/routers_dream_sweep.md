# `routers.dream_sweep`

<small>`routers/dream_sweep.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/dream_sweep.py)</small>

Internal Scheduler entrypoint; never expose per-user dream reports.

**`SWEEP_JOB`** = `'dream-agent-sweep-hourly'`

**`HALF_HOUR_SWEEP_ENV`** = `'DREAM_HALF_HOUR_SWEEP_ENABLED'`


## Functions

### `async canary_dream_agent(_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/dream-agent/canary', include_in_schema=False)` `@read_origin('job:dream_agent_canary')`

### `async sweep_dream_agent(request: Request, _retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/dream-agent/sweep', include_in_schema=False)` `@read_origin('job:dream_agent_sweep')`

## Internal functions

### `_half_hour_tick(scheduled_at: str) -> bool`

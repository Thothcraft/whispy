# `routers.candidate_integration_sweep`

<small>`routers/candidate_integration_sweep.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/candidate_integration_sweep.py)</small>

Internal Scheduler entrypoint for the candidate integration outbox sweep.

## Functions

### `async sweep_candidate_integrations(_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/candidate-integrations/sweep', include_in_schema=False)` `@read_origin('job:candidate_integration_sweep')`

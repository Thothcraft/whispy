# `routers.error_class_sweep`

<small>`routers/error_class_sweep.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/error_class_sweep.py)</small>

Internal Scheduler entrypoint for the error-class sentinel sweep.

## Functions

### `async sweep_error_classes(_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/error-class-alerts/sweep', include_in_schema=False)` `@read_origin('job:error_class_sweep')`

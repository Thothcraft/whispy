# `routers.app_review_config_sweep`

<small>`routers/app_review_config_sweep.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/app_review_config_sweep.py)</small>

Internal endpoints for the app-review visibility lifecycle.

**`_VERSION_PATTERN`** = `re.compile('^(?:0|[1-9][0-9]*)\\.(?:0|[1-9][0-9]*)\\.(?:0|[1-9][0-9]*)$')`

**`_VERSION_CODE_PATTERN`** = `re.compile('^[1-9][0-9]{0,9}$')`


## class `ReviewSubmission(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`platform`** = `Literal['ios', 'android']`
- **`version`** = `str`
- **`version_code`** = `str | None`
- **`submitted_at`** = `datetime`

### `validate_identity(self) -> 'ReviewSubmission'`

`@model_validator(mode='after')`

## Functions

### `record_review_submission(body: ReviewSubmission, submission_token: str | None = Header(default=None, alias='X-Review-Config-Token'))`

`@router.post('/v2/internal/app-review-config/submissions', include_in_schema=False, dependencies=[Depends(rate_limit_dependency('app_review_config_submission', requests_per_window=10, window_seconds=60))])`

### `sweep_app_review_config(_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/app-review-config/sweep', include_in_schema=False)` `@read_origin('job:app_review_config_sweep')`

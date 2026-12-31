# `routers.memory_admin`

<small>`routers/memory_admin.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/memory_admin.py)</small>

Canonical memory admin router (WS-G9).

Neutral ``memory_admin`` is the source of truth. Legacy ``memory_admin``
remains an importable alias. Registers ``/memory/admin/*`` paths.

## Functions

### `get_non_active_route_report(uid: str, run_id: Optional[str] = Query(None), expected_source_ids: Optional[str] = Query(None), secret_key: str = Header(...))`

`@router.get('/memory/admin/users/{uid}/non-active-route-report', tags=['admin', 'memory'], response_model=NonActiveRouteAuditReport)`

Surface memory non-active route accounting for admin/no-silent-loss audits.

Reads only `users/{uid}/non_active_memory_routes` through the shared report
fetcher. It does not query default Long-term `memory_items`; `context_only`
stays internal/audit-only and Archive remains an explicit product tier.

### `post_short_term_lifecycle_run(uid: str, run_id: str = Query(...), evaluated_at: Optional[str] = Query(None), limit: int = Query(500), secret_key: str = Header(...)) -> Payload`

`@router.post('/memory/admin/users/{uid}/short-term-lifecycle/run', tags=['admin', 'memory'], response_model=ShortTermLifecycleRunResponse)`

Run the memory Short-term lifecycle worker for one user.

The endpoint is an explicit admin/job entrypoint around the concrete
Firestore runner. It evaluates only authoritative Short-term `memory_items`,
persists idempotent lifecycle transition/audit records, and returns counts;
it does not expose Archive or stale Short-term through default reads.

## Internal functions

### `_parse_expected_source_ids(expected_source_ids: Optional[str]) -> Optional[List[str]]`

### `_require_admin_key(secret_key: str) -> None`

### `_parse_evaluated_at(evaluated_at: Optional[str]) -> datetime`

### `_validate_lifecycle_run_inputs(run_id: str, limit: int) -> None`

### `_short_term_lifecycle_response(*, uid: str, run_id: str, evaluated_at: datetime, report: ShortTermLifecycleWorkerReport) -> Payload`

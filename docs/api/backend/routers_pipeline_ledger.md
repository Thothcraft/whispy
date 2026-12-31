# `routers.pipeline_ledger`

<small>`routers/pipeline_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/pipeline_ledger.py)</small>

Operator-only, aggregate-only reads over the C1 in-flight ledger.

Two routes, both behind the same service-OIDC gate as the batch worker RPC:

- ``GET /v2/pipeline-ledger/census`` returns exact **fleet-global** counts by
  stage, stuck-past-deadline counts, the Home-visible share on the real-speech
  denominator, coverage and per-end-type latency. It never returns a uid,
  conversation id, title, transcript or audio path. The fleet-global read is the
  documented exception to the C1 owner-scoped helper and goes through
  ``pipeline_ledger.iter_global_window``.
- ``GET /v2/pipeline-ledger/explain/{conversation_id}`` returns one
  operator-supplied conversation's ledger transition list. It is for a human
  debugging one row, never for the ramp decision.

``explain`` is an **operator capability**, not a caller-scoped read: the
service-OIDC gate authenticates the census invoker service account, not an
individual owner, so any holder of that token can name any owner. The owner is
an explicit required binding and the audit log records only a hash of it.

## Functions

### `verify_census(request: Request) -> None`

Service-OIDC gate; unset env means this service is not a census target.

### `async get_census(start: str = Query(...), end: str = Query(...)) -> Any`

`@router.get('/census', include_in_schema=False)`

### `async get_explain(conversation_id: str, uid: str = Query(..., min_length=1, max_length=128)) -> Any`

`@router.get('/explain/{conversation_id}', include_in_schema=False)`

## Internal functions

### `_parse_time(value: str) -> float`

### `_owner(uid: str) -> str`

# `server.v1.automation`

<small>`server/v1/automation.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/automation.py)</small>

Brain v1 automation API — declarative rules evaluated server-side.

Automation lives in Brain (reasoning/orchestration layer): rules keep
firing while control surfaces are offline. ``POST /v1/automation/evaluate``
runs the caller's enabled rules against the current context snapshot —
the same non-expired states ``/v1/context/snapshot`` serves.

## class `RuleIn(BaseModel)`

- **`name`** = `str`
- **`when`** = `Dict[str, Any]`
- **`then`** = `Any`
- **`cooldown_s`** = `float`
- **`enabled`** = `bool`

## Functions

### `async list_rules(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/rules')`

### `async upsert_rule(body: RuleIn, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/rules', status_code=201)`

### `async delete_rule(name: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/rules/{name}')`

### `async evaluate_rules(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/evaluate')`

Evaluate the caller's enabled rules against current context
through the persistent runtime — durable rule state, recorded
executions, and real dispatch to Thoth nodes. The context/event path
invokes the same machinery; this endpoint exists for inspection.

### `async list_executions(limit: int = 50, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/executions')`

Rule-firing history — each execution links the triggering context
to the actions it dispatched (provenance chain).

### `async retry_queued_actions(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/retry')`

Dispatch every queued, unexpired action — bounded, never silent
infinite retry.

### `async list_actions(limit: int = 100, status: Optional[str] = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/actions')`

### `async get_action(action_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/actions/{action_id}')`

### `async redispatch_action(action_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/actions/{action_id}/dispatch')`

Retry dispatch of a queued action — idempotent on ``action_id``.

## Internal functions

### `_current_states(db: Session, user_id: int) -> List[Dict[str, Any]]`

Non-expired states — identical semantics to /v1/context/snapshot.

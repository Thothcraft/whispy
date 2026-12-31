# `routers.proactivity`

<small>`routers/proactivity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/proactivity.py)</small>

Compatibility stubs for the retired v2 proactivity producers.

# LIFECYCLE: one-time
# DELETE-AFTER: the proactivity ledger/budget retirement follow-up (one release
# after this PR): the real-time mentor and commitment follow-up producers were
# deleted, and these routes stay only so already-shipped app/desktop clients
# keep decoding responses instead of erroring during the compat window. Remove
# the routes, then the ledger, budget authority, redis and flags.

The feed always reports `enabled=false` with no items, and outcomes are a
recorded no-op, matching the wire contract the released clients were built
against.

## Functions

### `get_proactivity_feed(uid: Owner, limit: int = Query(20, ge=1, le=50), cursor: str = Query('', max_length=1024))`

`@router.get('/v1/proactivity/feed', response_model=ProactivityFeedResponse, operation_id='get_proactivity_feed', deprecated=True)`

### `record_proactivity_outcome(item_id: str, data: ProactivityOutcomeRequest, uid: Owner)`

`@router.post('/v1/proactivity/items/{item_id}/outcomes', response_model=ProactivityOutcomeResponse, operation_id='record_proactivity_outcome', deprecated=True)`

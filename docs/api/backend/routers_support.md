# `routers.support`

<small>`routers/support.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/support.py)</small>

Private, read-only support harness authenticated by the caller's Firebase token.

## Functions

### `normalize_support_email(email: str) -> str`

### `resolve_support_target(email: str) -> str`

### `audit_or_fail(actor_uid: str, action: Literal['lookup', 'trace'], uid: str, email: str, **window: datetime) -> None`

### `lookup_support_account(email: str = Query(...), caller_uid: str = Depends(get_support_caller_uid))`

`@router.get('/lookup', response_model=SupportLookupResponse)`

### `trace_support_recordings(email: str = Query(...), input_from: str = Query(..., alias='from'), input_to: str = Query(..., alias='to'), caller_uid: str = Depends(get_support_caller_uid))`

`@router.get('/trace', response_model=SupportTraceResponse)`

# `routers.chat_first_e2e`

<small>`routers/chat_first_e2e.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/chat_first_e2e.py)</small>

Local/offline-only control plane for the named Chat-first E2E bundle.

## Functions

### `prepare_chat_first_e2e_fixture(request: ChatFirstE2EPrepareRequest, uid: str = Depends(auth.get_current_user_uid)) -> ChatFirstE2EFixtureSnapshot`

`@router.post('/prepare', response_model=ChatFirstE2EFixtureSnapshot)`

### `advance_chat_first_e2e_fixture_clock(request: ChatFirstE2EAdvanceRequest, uid: str = Depends(auth.get_current_user_uid)) -> ChatFirstE2EFixtureSnapshot`

`@router.post('/advance-clock', response_model=ChatFirstE2EFixtureSnapshot)`

### `get_chat_first_e2e_fixture_snapshot(uid: str = Depends(auth.get_current_user_uid)) -> ChatFirstE2EFixtureSnapshot`

`@router.get('/snapshot', response_model=ChatFirstE2EFixtureSnapshot)`

## Internal functions

### `_raise_harness_error(exc: RuntimeError) -> NoReturn`

### `_require_local_harness() -> None`

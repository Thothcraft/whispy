# `routers.chat_first`

<small>`routers/chat_first.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/chat_first.py)</small>

Server authorization for the local desktop chat-first block tool.

The local kernel owns its journal. This route validates capability and
canonical references only; it never creates, updates, or syncs a chat row.

## Functions

### `validate_chat_first_blocks(payload: Annotated[Any, Body()], uid: str = Depends(auth.get_current_user_uid)) -> ChatFirstBlockValidationReceipt`

`@router.post('/v1/chat-first/blocks/validate', response_model=ChatFirstBlockValidationReceipt, tags=['chat-first'])`

Validate all requested blocks or return a typed no-mutation rejection.

### `materialize_prompts_v1(request: MaterializePromptsRequest, uid: str = Depends(auth.get_current_user_uid)) -> LegacyMaterializePromptsResponse`

`@router.post('/v1/chat/materialize-prompts', response_model=LegacyMaterializePromptsResponse, tags=['chat-first'], operation_id='materialize_prompts_v1_chat_materialize_prompts_post')`

Preserve the released block union; new receipt types remain pending for v2 clients.

### `materialize_prompts(request: MaterializePromptsRequest, uid: str = Depends(auth.get_current_user_uid)) -> MaterializePromptsResponse`

`@router.post('/v2/chat/materialize-prompts', response_model=MaterializePromptsResponse, tags=['chat-first'])`

### `record_chat_deferral(request: DeferralCreateRequest, uid: str = Depends(auth.get_current_user_uid)) -> DeferralReceipt`

`@router.post('/v1/chat/deferrals', response_model=DeferralReceipt, tags=['chat-first'])`

Receive one idempotent kernel-outbox deferral without touching Chat state.

## Internal functions

### `_eligibility(uid: str)`

Resolve Chat-first authority through the shared fail-closed boundary.

Providers are passed explicitly so this route keeps its narrow unit-test
seams; other feature ingress uses the utility's production defaults.

### `_require_materialization_capability(uid: str, *, owner_fence: str, control_generation: int)`

Reject stale or off desktop ingress before reading any proactive state.

### `_entity_available(uid: str, block: ChatFirstJournalBlockSpec) -> bool`

### `_materialize_prompts(request: MaterializePromptsRequest, uid: str, *, exclude_block_types: set[str] | frozenset[str] | None = None) -> MaterializePromptsResponse`

Retired delivery boundary for released clients: Chat needs a user turn.

Return no queued or historical intents, without reading or preparing the
proactive store. Rich blocks still use the capability-scoped validate tool.

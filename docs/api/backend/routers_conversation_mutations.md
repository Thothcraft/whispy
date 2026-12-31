# `routers.conversation_mutations`

<small>`routers/conversation_mutations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/conversation_mutations.py)</small>

Authenticated HTTP contract for durable conversation mutations.

## Functions

### `apply_conversation_sync_mutation(conversation_id: str, request: ConversationSyncMutationRequest, uid: str = Depends(auth.get_current_user_uid), http_request: Request = None)`

`@router.post('/v1/conversations/{conversation_id}/mutations', tags=['conversations'], response_model=ConversationSyncMutationResponse, responses={409: {'model': ConversationSyncConflictResponse}})`

Apply or exactly replay one durable optimistic conversation mutation.

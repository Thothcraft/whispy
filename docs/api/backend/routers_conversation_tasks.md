# `routers.conversation_tasks`

<small>`routers/conversation_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/conversation_tasks.py)</small>

Read-only task presence and cursor-paged task-bearing conversations.

## Functions

### `async task_presence(data: ConversationTaskPresenceRequest, request: Request, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:task-presence')))`

`@router.post('/v1/conversations/task-presence', response_model=ConversationTaskPresenceResponse, tags=['conversations'])`

### `async conversations_with_tasks(data: TaskConversationPageRequest, request: Request, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:search')))`

`@router.post('/v1/conversations/with-tasks/page', response_model=TaskConversationPageResponse, tags=['conversations'])`

# `routers.chat_sessions`

<small>`routers/chat_sessions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/chat_sessions.py)</small>

Chat sessions and messages (v2).

Chat sessions (v2) provide multi-session chat with title, preview, and starring.
Messages are persistence-only writes (no LLM streaming) — they use
/v2/desktop/messages to avoid conflict with chat.py's /v2/messages which
streams AI responses.

**`_LEDGER_SURFACES`** = `{'text': FeedbackSurface.chat_text, 'voice': FeedbackSurface.chat_voice, 'notification': FeedbackSurface.chat_notificati`


## class `CreateChatSessionRequest(BaseModel)`

- **`title`** = `str | None`
- **`app_id`** = `str | None`

## class `UpdateChatSessionRequest(BaseModel)`

- **`title`** = `str | None`
- **`starred`** = `bool | None`

## class `SaveMessageRequest(BaseModel)`

- **`text`** = `str`
- **`sender`** = `str`
- **`app_id`** = `str | None`
- **`session_id`** = `str | None`
- **`metadata`** = `str | None`
- **`content_blocks`** = `list[dict[str, Any]] | None`
- **`client_message_id`** = `str | None`
- **`message_source`** = `str`
- **`journal_revision`** = `int | None`

## class `RateMessageRequest(BaseModel)`

- **`rating`** = `int | None`
- **`app_version`** = `str | None`
- **`reason`** = `FeedbackReason | None`
- **`comment`** = `str | None`
- **`surface`** = `str`

## class `InitialMessageRequest(BaseModel)`

- **`session_id`** = `str`
- **`app_id`** = `str | None`

## class `TitleMessageInput(BaseModel)`

- **`text`** = `str`
- **`sender`** = `str`

## class `GenerateTitleRequest(BaseModel)`

- **`session_id`** = `str`
- **`messages`** = `List[TitleMessageInput]`

## class `ChatMessageCountResponse(BaseModel)`

- **`count`** = `int`

## class `DesktopMessageReconcilePageResponse(BaseModel)`

- **`messages`** = `list[Message]`
- **`next_cursor`** = `str | None`
- **`has_more`** = `bool`

## Functions

### `create_chat_session(request: CreateChatSessionRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v2/chat-sessions', tags=['chat-sessions'], response_model=ChatSessionResponse)`

### `get_chat_sessions(app_id: str | None = Query(None), limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), starred: bool | None = Query(None), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v2/chat-sessions', tags=['chat-sessions'], response_model=list[ChatSessionResponse])`

### `get_chat_session(session_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v2/chat-sessions/{session_id}', tags=['chat-sessions'], response_model=ChatSessionResponse)`

### `update_chat_session(session_id: str, request: UpdateChatSessionRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v2/chat-sessions/{session_id}', tags=['chat-sessions'], response_model=ChatSessionResponse)`

### `delete_chat_session(session_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v2/chat-sessions/{session_id}', tags=['chat-sessions'], response_model=StatusResponse)`

### `save_message(request: SaveMessageRequest, http_request: Request, x_app_platform: str | None = Header(None), uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v2/desktop/messages', tags=['chat-sessions'], response_model=SaveMessageResponse)`

### `get_messages(app_id: str | None = Query(None), session_id: str | None = Query(None), limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v2/desktop/messages', tags=['chat-sessions'], response_model=list[Message])`

### `reconcile_messages(app_id: str | None = Query(None), session_id: str | None = Query(None), limit: int = Query(100, ge=1, le=100), cursor: str | None = Query(None, min_length=1, max_length=200), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v2/desktop/messages/reconcile', tags=['chat-sessions'], response_model=DesktopMessageReconcilePageResponse)`

### `delete_messages(app_id: str | None = Query(None), session_id: str | None = Query(None), uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v2/desktop/messages', tags=['chat-sessions'], response_model=DeleteMessagesResponse)`

### `rate_message(message_id: str, request: RateMessageRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v2/desktop/messages/{message_id}/rating', tags=['chat-sessions'], response_model=StatusResponse)`

### `create_initial_message(request: InitialMessageRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'chat:initial'))))`

`@router.post('/v2/chat/initial-message', tags=['chat-sessions'], response_model=InitialMessageResponse)`

Generate an initial greeting message for a chat session.

Delegates to the shared chat helper which
handles persona detection, previous message context, and LLM generation.

### `generate_session_title(request: GenerateTitleRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'chat:initial'))))`

`@router.post('/v2/chat/generate-title', tags=['chat-sessions'], response_model=GenerateTitleResponse)`

Generate a title for a chat session based on its messages.

### `get_chat_message_count(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/stats/chat-messages', tags=['chat-sessions'], response_model=ChatMessageCountResponse)`

Get total count of chat messages for the user.

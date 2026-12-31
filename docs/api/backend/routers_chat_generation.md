# `routers.chat_generation`

<small>`routers/chat_generation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/chat_generation.py)</small>

Stateless chat generation (v2).

``POST /v2/messages`` (``routers/chat.py``) owns the user's chat state: it persists
the human turn, attributes a chat quota question to it, runs goal extraction, and
persists the generated answer. Automated drafting surfaces (the AI clone) only need
the generated text, so routing them through that endpoint writes machine turns into
the human's canonical chat history.

This module exposes the same generation path with persistence and session identity
removed. It lives beside ``routers/chat.py`` rather than inside it so the persisting
and non-persisting surfaces cannot drift into sharing state by accident.

## Functions

### `async generate_reply(data: GenerateReplyRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'chat:send_message')), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v2/chat/generate-reply', tags=['chat'], response_model=GenerateReplyResponse)`

Stateless owner-authenticated reply generation.

Same generation path as ``POST /v2/messages`` (``execute_chat_stream``) with the
persistence and session identity removed: no human or AI message is written to the
owner's chat history, no chat session is acquired or mutated, and no chat quota
question is attributed to the conversation. Automated drafting surfaces (the AI
clone) must use this instead of ``/v2/messages`` so machine-generated turns never
contaminate the human's chat.

Error contract is explicit: streamed ``error: `` frames and the canned answer the
stream stages alongside ``callback_data['error']`` are never returned as reply
text. A failed generation is an HTTP 502 with ``{'error': <reason>}``.

# `routers.chat`

<small>`routers/chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/chat.py)</small>

Chat surface: /v2/messages agentic chat with SSE streaming, voice-message
transcription, chat files, ratings, shares, and device-tool result intake.

The route's real responsibility is stream discipline -- setup/first-event
deadlines, heartbeats, the typed failure protocol for opted-in clients, and
bounded provider retries -- while prompt assembly and tool loops live in
utils.chat_turn (backend/docs/chat-system.md).

**`_WS_IDLE_TIMEOUT_S`** = `60`

**`_MAX_PCM_BODY_BYTES`** = `200000000`


## class `VoiceMessageTranscriptionResponse(BaseModel)`

- **`transcript`** = `str`
- **`language`** = `Optional[str]`
- **`stt_provider`** = `Optional[str]`
- **`stt_model`** = `Optional[str]`
- **`outcome`** = `Optional[WireTranscriptionOutcome]`

## class `TranscriptionErrorDetail(BaseModel)`

- **`error`** = `str`
- **`outcome`** = `WireTranscriptionOutcome`
- **`provider`** = `str`
- **`retryable`** = `bool`
- **`message`** = `str`

## class `TranscriptionErrorResponse(BaseModel)`

- **`detail`** = `TranscriptionErrorDetail`

## class `MessageReportResponse(BaseModel)`

- **`message`** = `str`

## class `ChatRatingResponse(BaseModel)`

- **`status`** = `str`

## class `ShareChatMessagesResponse(BaseModel)`

- **`url`** = `str`
- **`token`** = `str`

## class `SharedChatMessage(BaseModel)`

- **`id`** = `str`
- **`text`** = `str`
- **`sender`** = `str`
- **`created_at`** = `Optional[str]`

## class `SharedChatMessagesResponse(BaseModel)`

- **`sender_name`** = `str`
- **`messages`** = `List[SharedChatMessage]`
- **`count`** = `int`

## class `_PTTStreamSession` *(internal)*

PTT transcribe-stream state exposed as the shared ``LiveSTTSession``.

``send_live_stt_audio`` and ``terminate_live_stt_session`` operate on this
protocol, so the PTT surface shares listen's failover-aware send path and
terminal handling instead of carrying its own copy. Only the terminal path
writes to it; the endpoint's closure state stays authoritative and adopts
the verdict (``_mark_stt_terminal``) right after the shared call returns.

### `__init__(self) -> None`

## Functions

### `filter_messages(messages, app_id)`

### `send_message(data: SendMessageRequest, request: Request, plugin_id: Optional[str] = None, app_id: Optional[str] = None, chat_session_id: Optional[str] = None, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'chat:send_message')), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v2/messages', tags=['chat'], response_model=ResponseMessage)`

### `submit_device_tool_result(call_id: str, data: DeviceToolResultRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'chat:device_tool_result')))`

`@router.post('/v2/messages/device-tool/{call_id}/result', tags=['chat'], response_model=DeviceToolResultResponse)`

Deliver a client's result for an in-flight device tool call.

The awaiting tool coroutine may be on a different worker than this request,
so the result is handed over through Redis rather than an in-process future.
The key is scoped by uid, so one user cannot answer another user's call.

A result is only accepted for a call that is actually in flight for this uid.
Without that check the endpoint is a write primitive: an authenticated caller
could invent call ids and park an oversized value in shared Redis for each
one, at the full rate limit, for the length of the TTL.

### `report_message(message_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v2/messages/{message_id}/report', tags=['chat'], response_model=MessageReportResponse)`

### `clear_chat_messages(app_id: Optional[str] = None, plugin_id: Optional[str] = None, chat_session_id: Optional[str] = None, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v2/messages', tags=['chat'], response_model=Message)`

### `create_initial_message(app_id: Optional[str] = None, plugin_id: Optional[str] = None, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'chat:initial')))`

`@router.post('/v2/initial-message', tags=['chat'], response_model=Message)`

### `get_messages(plugin_id: Optional[str] = None, app_id: Optional[str] = None, chat_session_id: Optional[str] = None, limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v2/messages', response_model=List[Message], tags=['chat'])`

### `create_voice_message_stream(files: List[UploadFile] = File(...), language: Optional[str] = Form(None), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'voice:message')), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v2/voice-messages', response_class=StreamingResponse, responses={200: {'description': 'Server-sent event stream of chat message chunks.', 'content': {'text/event-stream': {'schema': {'type': 'string'}}}}})` `@max_part_size(VOICE_MESSAGE_MAX_PART_SIZE)`

### `async transcribe_voice_message(request: Request, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'voice:transcribe')), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v2/voice-message/transcribe', response_model=VoiceMessageTranscriptionResponse, responses={400: {'model': TranscriptionErrorResponse, 'description': 'Invalid audio input'}, 502: {'model': TranscriptionErrorResponse, 'description': 'Upstream or unexpected-empty result'}, 503: {'model': TranscriptionErrorResponse, 'description': 'Provider configuration unavailable'}, 504: {'model': TranscriptionErrorResponse, 'description': 'Provider timeout'}})` `@allowance_operation('ptt', live=False)`

Transcribe audio and return the transcript text.

Accepts two content types:
- multipart/form-data: file upload with optional 'language' form field (mobile)
- application/octet-stream: raw PCM bytes with query params (desktop PTT)

Returns {"transcript": "...", "language": "..."}.

### `async transcribe_voice_message_stream(websocket: WebSocket, uid: str = Depends(auth.get_current_user_uid_ws_listen), language: str = 'en', sample_rate: int = 16000, codec: str = 'linear16', channels: int = 1, keywords: Optional[str] = None, x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.websocket('/v2/voice-message/transcribe-stream')` `@allowance_operation('ptt', live=True)`

WebSocket endpoint for PTT live mode transcription-only streaming.

Receives binary PCM audio chunks, streams them to the selected non-Deepgram
provider, and returns
transcript segments in real-time. No conversation lifecycle, no memory
extraction, no pusher — just audio in, transcript out.

Query params:
    language: Language code (default 'en')
    sample_rate: Audio sample rate in Hz (default 16000)
    codec: Audio codec, must be 'linear16' (default 'linear16')
    channels: Number of audio channels (default 1)
    keywords: Comma-separated context terms to boost recognition

Client sends:
    - binary frames: audio data (PCM 16-bit)
    - text "finalize": flush remaining audio + trigger provider finalization
Server sends: JSON arrays of transcript segments
    [{"speaker": "SPEAKER_00", "start": 0.0, "end": 1.5, "text": "Hello world",
      "is_user": false, "person_id": null}]
    A recoverable mid-session provider death fails over to the next
    provider in the chain transparently. When the chain is exhausted the
    client first receives a service-status event
    ({"type": "service_status", "status": "stt_failed", ...}) and then a
    WebSocket close 1011 — the same terminal contract as /v4/listen.

### `upload_file_chat(files: List[UploadFile] = File(...), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'file:upload')))`

`@router.post('/v2/files', response_model=List[FileChat], tags=['chat'])` `@max_part_size(CHAT_FILE_MAX_PART_SIZE)`

### `upload_file_chat_v1(files: List[UploadFile] = File(...), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'file:upload')))`

`@router.post('/v1/files', response_model=List[FileChat], tags=['chat'], operation_id='upload_file_chat_v1_files_post')` `@max_part_size(CHAT_FILE_MAX_PART_SIZE)`

### `report_message_v1(message_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/messages/{message_id}/report', tags=['chat'], response_model=dict, operation_id='report_message_v1_messages__message_id__report_post')`

### `clear_chat_messages_v1(plugin_id: Optional[str] = None, app_id: Optional[str] = None, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/messages', tags=['chat'], response_model=Message, operation_id='clear_chat_messages_v1_messages_delete')`

### `create_initial_message_v1(plugin_id: Optional[str] = None, app_id: Optional[str] = None, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'chat:initial')))`

`@router.post('/v1/initial-message', tags=['chat'], response_model=Message, operation_id='create_initial_message_v1_initial_message_post')`

### `rate_message(message_id: str, data: RateMessageRequest, x_app_platform: str | None = Header(None, alias='X-App-Platform'), x_app_version: str | None = Header(None, alias='X-App-Version'), x_app_build: str | None = Header(None, alias='X-App-Build'), uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v2/messages/{message_id}/rating', tags=['chat'], response_model=ChatRatingResponse)`

Rate a chat message (thumbs up/down). Used by desktop client.

### `share_chat_messages(data: ShareChatMessagesRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v2/messages/share', tags=['chat'], response_model=ShareChatMessagesResponse)`

Create a shareable link for chat messages.

### `get_shared_chat_messages(token: str)`

`@router.get('/v2/messages/shared/{token}', tags=['chat'], response_model=SharedChatMessagesResponse)`

Public endpoint — get shared chat messages (no auth required).

## Internal functions

### `_transcription_http_error(failure: TranscriptionFailure, error: BaseException | None = None) -> HTTPException`

### `_cleanup_temp_voice_wavs(paths: List[str], uid: str) -> None`

### `_parse_context_keywords(raw: Optional[str]) -> List[str]`

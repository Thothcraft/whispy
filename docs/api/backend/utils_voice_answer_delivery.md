# `utils.voice_answer_delivery`

<small>`utils/voice_answer_delivery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/voice_answer_delivery.py)</small>

Own one staged voice-answer push independently of the SSE iterator lifetime.

**`VOICE_ANSWER_NOTIFICATION_TIMEOUT_SECONDS`** = `2.0`

**`VOICE_STREAM_CLOSE_TIMEOUT_SECONDS`** = `2.0`


## class `VoiceAnswerDelivery`

Register before done; dispatch once after the response send returns or fails.

### `__init__(self) -> None`

### `register(self, message_id: str, send: NotificationSend) -> None`

### `async dispatch(self) -> None`

## class `VoiceAnswerStreamingResponse(StreamingResponse)`

Finish the response-owned push even when ASGI disconnect skips BackgroundTask.

### `__init__(self, content: AsyncGenerator[str, None], delivery: VoiceAnswerDelivery) -> None`

### `async __call__(self, scope: Scope, receive: Receive, send: Send) -> None`

### `async stream_response(self, send: Send) -> None`

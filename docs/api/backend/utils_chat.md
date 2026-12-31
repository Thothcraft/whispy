# `utils.chat`

<small>`utils/chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/chat.py)</small>

**`CHAT_STREAM_ERROR_TEXT`** = `'Sorry, something went wrong while generating a response. Please try again.'`


## Functions

### `acquire_chat_session(uid: str, app_id: Optional[str] = None)`

### `initial_message_util(uid: str, app_id: Optional[str] = None, chat_session_id: Optional[str] = None)`

### `resolve_voice_message_language(uid: str, request_language: Optional[str]) -> str`

Determine language selection for voice message transcription.

Returns a single language string: either a specific language code (e.g., 'en', 'es')
or 'multi' for auto-detection mode.

### `transcribe_voice_message_segment(path: str, uid: str, language: str = 'multi', *, return_provider: bool = False) -> Any`

### `transcribe_pcm_bytes(audio_bytes: bytes, uid: str, language: str = 'multi', encoding: str = 'linear16', sample_rate: int = 16000, channels: int = 1, keywords: Optional[List[str]] = None, *, return_provider: bool = False) -> Any`

Transcribe raw PCM audio bytes through the selected pre-recorded STT provider.

Skips GCS upload and WAV conversion for maximum speed.
Used by desktop PTT batch mode.

### `process_voice_message_segment(path: str, uid: str, language: str = 'multi')`

### `build_stream_error_reply(uid: str, app_id: Optional[str] = None, chat_session: Optional[ChatSession] = None) -> ResponseMessage`

Persist and return a graceful fallback AI reply for a chat turn that
failed mid-stream without producing an answer.

Without this, the SSE stream ends as a clean 200 with no ``done:`` frame and
every client renders a blank assistant bubble. Mirrors
``_build_quota_exceeded_reply``: the reply is persisted so the message the
client renders from the ``done:`` frame stays consistent with server-side
history (clients persist what they receive). The user's message is already
persisted by the caller, so only the AI reply is saved here. The raw
exception is logged upstream in ``execute_*_chat_stream`` and is never
surfaced to the client.

### `async emit_stream_error_fallback(uid: str, app_id: Optional[str], chat_session: Optional[ChatSession], *, label: str, error_recorded: bool, reason: Optional[str] = None, route: Optional[str] = None) -> str`

Build the SSE ``done:`` frame for a chat stream that ended without an answer.

The pipeline failed mid-stream (raw error already logged in
``execute_*_chat_stream``); this emits a graceful fallback so every client
renders real text instead of a blank bubble. ``label`` distinguishes the
calling surface (e.g. ``'chat'`` / ``'voice_chat'``) in server-side logs.

This is a fail-open correctness degrade (real LLM answer -> canned text), so
it records the shared fallback metric exactly once. Normal path persists the
reply and reports ``degraded``; if the Firestore write itself fails we still
emit an in-memory ``done:`` frame (unpersisted -- client/server history
diverges for this turn) and report ``exhausted``. Returns the full
``"done: ...\n\n"`` frame.

### `async process_voice_message_segment_stream(path: str, uid: str, language: str = 'multi', platform: Optional[str] = None, *, register_answer: Callable[[str, Callable[[], Awaitable[int]]], None]) -> AsyncGenerator[str, None]`

### `send_chat_message_notification(user_id: str, app_name: str, app_id: str, message: str, message_id: str)`

### `async send_chat_message_notification_async(user_id: str, app_name: str, app_id: str, message: str, message_id: str) -> int`

Async notification boundary for streaming chat responses.

## Internal functions

### `_log_skipped_memory(member, exc) -> None`

### `_log_skipped_message(record, exc) -> None`

### `_prepare_voice_message_url(path: str) -> str`

Create the signed input URL and schedule its cleanup on the storage lane.

### `_validated_wav_is_silent(path: str, *, provider: str) -> bool`

Return strict VAD silence without converting decode failures to silence.

### `_transcribe_voice_message_url(url: str, path: str, language: str, detect_language: bool = True, *, return_provider: bool = False) -> Any`

Run the synchronous prerecorded-STT pipeline for one signed URL.

### `_new_stream_error_message(app_id: Optional[str], chat_session: Optional[ChatSession]) -> Message`

Construct (but do not persist) the canned fallback AI message.

### `_chat_message_notification(app_id: str, message: str, message_id: str) -> NotificationMessage`

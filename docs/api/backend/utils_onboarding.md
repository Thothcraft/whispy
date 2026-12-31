# `utils.onboarding`

<small>`utils/onboarding.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/onboarding.py)</small>

## class `OnboardingHandler`

Handles onboarding question flow via websocket

- **`OMI_SPEAKER_ID`** = `99`

### `__init__(self, uid: str, send_message: Callable[[Dict[str, Any]], Awaitable[None]], stream_transcript: Optional[Callable[[List[Dict[str, Any]]], None]] = None, session_id: Optional[str] = None) -> None`

### `current_question(self) -> Optional[Dict[str, str]]`

`@property`

### `update_segment_timing(self, segments: List[Dict[str, Any]]) -> None`

Update timing tracking based on received segments.

### `on_segments_received(self, segments: List[Dict[str, Any]]) -> None`

Called when new transcript segments are received

### `async skip_current_question(self) -> None`

Skip the current question and move to the next one

### `async start(self) -> None`

Start the question flow after the client has attached its listener.

The client explicitly requests this transition so the first question cannot
race the WebSocket subscription that consumes it. Repeated requests are safe
and do not inject duplicate question segments.

### `async send_current_question(self) -> None`

Send current question to client and inject as transcript segment

### `cleanup(self) -> None`

Cleanup resources

**Internal methods**

### `_get_elapsed_time(self) -> float`

Get elapsed time since onboarding started.

### `_create_question_segment(self) -> Optional[Dict[str, Any]]`

Create a transcript segment for the current question.

### `async _silence_check(self) -> None`

Check answer after 2 seconds of silence

### `async _check_answer(self) -> None`

Use AI to check if question was answered

### `async _ai_check_answer(self, question: str, transcript: str) -> bool`

Use AI to determine if answer is valid

### `async _send_event(self, event_type: str, data: Dict[str, Any]) -> None`

Send message event to client

### `async _complete_onboarding(self) -> None`

Signal completion when all questions answered.

The conversation is already being created/updated by the normal
transcription flow in transcribe.py. We just signal completion
so the client can finalize the speech profile and trigger
conversation processing.

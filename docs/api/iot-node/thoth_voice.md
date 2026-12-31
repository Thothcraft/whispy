# `thoth.voice`

<small>`thoth/voice.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/voice.py)</small>

Voice session orchestration — earbuds double-tap → spoken chat with the
local assistant (thothcraft buds feature).

Flow: the buds raise a ``thoth_voice_toggle`` gesture → the daemon opens a
:class:`VoiceSession`, pushes ``listening`` session state back to the buds,
then the client (app/desktop) POSTs audio turns to ``/api/v1/voice/turn``:

    wav bytes → AIServices.stt → Assistant.chat → AIServices.tts
    → {transcript, reply, audio_b64}  (+ session state feedback)

The session object tracks its open/turn counters so the API can report
state; audio I/O stays with the client (the phone plays the TTS reply
through the buds' classic-BT audio link).

**`_IDLE_TIMEOUT_S`** = `120.0`


## class `VoiceSession`

One live voice-chat session on the node.

### `__init__(self, ai: Any, assistant: Any, feedback: Optional[Callable[[str], Any]] = None, emit_event: Optional[Callable[[str, Dict[str, Any]], Any]] = None, device_id: str = '')`

### `expired(self, now: Optional[float] = None) -> bool`

### `status(self) -> Dict[str, Any]`

### `turn(self, wav_bytes: bytes, language: Optional[str] = None, speak: bool = True) -> Dict[str, Any]`

One turn: wav → transcript → assistant reply → optional TTS audio.

### `close(self) -> None`

**Internal methods**

### `_set_state(self, state: str) -> None`

### `_event(self, kind: str, **data) -> None`

## class `VoiceManager`

Owns the at-most-one live voice session + the gesture hook.

### `__init__(self, ai: Any, assistant: Any, feedback_for: Callable[[str], Optional[Callable[[str], Any]]], emit_event: Optional[Callable[[str, Dict[str, Any]], Any]] = None)`

### `session(self) -> Optional[VoiceSession]`

### `open(self, device_id: str = '') -> VoiceSession`

### `close(self) -> None`

### `on_gesture(self, event: Dict[str, Any]) -> Dict[str, Any]`

wearable.gesture.v1 value → maybe open/close a voice session.

``double_tap`` or the ``thoth_voice_toggle`` action toggles a session;
``thoth_voice_end``/``long_press`` always ends it. Other gestures are
ignored (``{"handled": False}``).

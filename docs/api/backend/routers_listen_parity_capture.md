# `routers.listen.parity_capture`

<small>`routers/listen/parity_capture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/parity_capture.py)</small>

Fail-closed dev-only parity-pack capture for the live listen STT seam.

**`MAX_CAPTURE_EVENTS`** = `1000`

**`MAX_CAPTURE_AUDIO_BYTES`** = `8 * 1024 * 1024`


## class `ListenParityCapture`

Small listener-side adapter around the pack's generic ``CaptureTap``.

The adapter has no effect unless the existing whitelist allows the Firebase
UID and a restricted absolute root has been supplied. Event bodies are only
serialized into that local root; logs contain no principal or payload data.

### `__init__(self, invocation: CaptureInvocation | None, *, environ: Mapping[str, str] | None = None) -> None`

### `from_environ(cls, *, principal_id: str, session_id: str, provider: str, model: str, request: Mapping[str, Any], environ: Mapping[str, str] | None = None) -> 'ListenParityCapture'`

`@classmethod`

### `reselect(self, *, provider: str, model: str, request: Mapping[str, Any]) -> bool`

Refresh initial route metadata while retaining cap-paused client audio.

### `enabled(self) -> bool`

`@property`

### `observe_client_audio(self, audio: bytes) -> None`

### `observe_outbound_stt(self, audio: bytes) -> None`

### `observe_inbound_stt(self, segments: list[dict[str, Any]]) -> None`

### `persist(self) -> None`

**Internal methods**

### `_observe_audio(self, direction: str, audio: bytes) -> None`

### `_can_observe(self, audio_bytes: int = 0) -> bool`

### `_observe(self, direction: str, payload: Mapping[str, Any], audio_bytes: int = 0) -> None`

## Internal functions

### `_anonymous_id(*parts: str) -> str`

Create an opaque stable-in-session identifier without retaining a UID.

### `_capture_root(environ: Mapping[str, str]) -> Path | None`

### `_allowlist_decision_reason(whitelist: CaptureWhitelist, principal_id: str | None) -> str`

Classify the existing gate without retaining or emitting its principal.

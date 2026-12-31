# `routers.transcribe`

<small>`routers/transcribe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/transcribe.py)</small>

Public WebSocket routes for the listen transcription pipeline.

The long-lived implementation lives in :mod:`routers.listen`.  This module is
deliberately kept as the stable route and monkeypatch facade for app and test
callers that have historically imported ``routers.transcribe._stream_handler``.

**`_ACCOUNT_DELETION_RECHECK_SECONDS`** = `30`


## Functions

### `async listen_handler(websocket: WebSocket, uid: str = Depends(auth.get_current_user_uid_ws_listen), language: str = 'en', sample_rate: int = 8000, codec: str = 'pcm8', channels: int = 1, include_speech_profile: bool = True, stt_service: Optional[str] = None, conversation_timeout: int = 120, source: Optional[str] = None, custom_stt: str = 'disabled', onboarding: str = 'disabled', speaker_auto_assign: str = 'disabled', create_speakers: bool = True, vad_gate: str = '', call_id: Optional[str] = None, client_conversation_id: Optional[str] = None, conversation_role: str = 'ambient', speech_profile_redo: str = 'disabled', screen_evidence: str = 'disabled', local_preview: str = 'disabled') -> None`

`@router.websocket('/v4/listen')`

### `async web_listen_handler(websocket: WebSocket, language: str = 'en', sample_rate: int = 8000, codec: str = 'pcm8', channels: int = 1, include_speech_profile: bool = True, conversation_timeout: int = 120, source: Optional[str] = None, custom_stt: str = 'disabled', onboarding: str = 'disabled', call_id: Optional[str] = None, client_conversation_id: Optional[str] = None) -> None`

`@router.websocket('/v4/web/listen')`

## Internal functions

### `async _wait_for_account_deletion_recheck() -> None`

### `async _watch_account_deletion(request: ListenRequest) -> None`

Close an accepted listen socket when its durable owner fence changes.

### `async _run_listen_session_with_deletion_fence(request: ListenRequest) -> None`

### `async _stream_handler(websocket: WebSocket, uid: str, language: str = 'en', sample_rate: int = 8000, codec: str = 'pcm8', channels: int = 1, include_speech_profile: bool = True, stt_service: Optional[str] = None, conversation_timeout: int = 120, source: Optional[str] = None, custom_stt_mode: CustomSttMode = CustomSttMode.disabled, onboarding_mode: bool = False, speaker_auto_assign_enabled: bool = False, create_speakers: bool = True, vad_gate_override: Optional[str] = None, call_id: Optional[str] = None, client_conversation_id: Optional[str] = None, client_device_context: Optional[ClientDeviceContext] = None, *, conversation_role: str = 'ambient', geolocation: Optional[Geolocation] = None, speech_profile_redo: bool = False, screen_evidence_pass: bool = False, local_preview: bool = False) -> None`

Compatibility facade for the accepted-socket listen session.

### `async _listen(websocket: WebSocket, uid: str, language: str = 'en', sample_rate: int = 8000, codec: str = 'pcm8', channels: int = 1, include_speech_profile: bool = True, stt_service: Optional[str] = None, conversation_timeout: int = 120, source: Optional[str] = None, custom_stt_mode: CustomSttMode = CustomSttMode.disabled, onboarding_mode: bool = False, speaker_auto_assign_enabled: bool = False, create_speakers: bool = True, vad_gate_override: Optional[str] = None, call_id: Optional[str] = None, client_conversation_id: Optional[str] = None, conversation_role: str = 'ambient', geolocation: Optional[Geolocation] = None, speech_profile_redo: bool = False, screen_evidence_pass: bool = False, local_preview: bool = False) -> None`

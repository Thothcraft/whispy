# `routers.tts`

<small>`routers/tts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/tts.py)</small>

Mobile read-aloud TTS route with Gemini and legacy ElevenLabs providers.

Provides the mobile TTS contract so mobile clients can play
Omi's spoken responses in background / lock-screen scenarios without shipping
provider credentials to the client.

Rate limits per user (Redis-backed sliding-window + daily counter):
  - 50 requests per rolling 60 seconds → 429
  - 10,000 characters per UTC day → 429
  - 5,000 characters per single request (hard cap, 400)

**`_TTS_BURST_PER_MINUTE`** = `50`

**`_TTS_DAILY_CHAR_LIMIT`** = `10000`

**`_TTS_BURST_WINDOW_SECS`** = `60`

**`_TTS_REQUEST_CHAR_LIMIT`** = `5000`

**`_ELEVENLABS_URL`** = `'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}'`


## Functions

### `list_tts_voices(uid: str = Depends(auth.get_current_user_uid)) -> TtsVoiceCatalog`

`@router.get('/v1/tts/voices', tags=['tts'], response_model=TtsVoiceCatalog)`

### `get_user_voice(uid: str = Depends(auth.get_current_user_uid)) -> AssistantVoicePreference`

`@router.get('/v1/users/voice', tags=['tts'], response_model=AssistantVoicePreference)`

### `update_user_voice(req: AssistantVoicePreferenceUpdate, uid: str = Depends(auth.get_current_user_uid)) -> AssistantVoicePreference`

`@router.patch('/v1/users/voice', tags=['tts'], response_model=AssistantVoicePreference)`

### `async tts_synthesize(req: TtsSynthesizeRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'tts:synthesize'))))`

`@router.post('/v2/tts/synthesize', tags=['tts'], response_class=StreamingResponse, responses={200: {'description': 'MP3 audio stream.', 'content': {'audio/mpeg': {'schema': {'type': 'string', 'format': 'binary'}}}}})`

Synthesize MP3 speech through Gemini, with a legacy rollback path.

## Internal functions

### `_is_valid_voice_id(voice_id: str) -> bool`

Alphanumeric only, 1-128 chars. Prevents path traversal against the
ElevenLabs URL template (e.g. `../../history` retargeting `xi-api-key`).

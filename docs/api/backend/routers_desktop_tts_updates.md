# `routers.desktop_tts_updates`

<small>`routers/desktop_tts_updates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_tts_updates.py)</small>

**`_OPENAI_TTS_URL`** = `'https://api.openai.com/v1/audio/speech'`

**`_OPENAI_TTS_MODEL`** = `'gpt-4o-mini-tts'`

**`_MAX_TTS_CHARS`** = `4096`

**`_TTS_BURST_PER_MINUTE`** = `20`

**`_TTS_DAILY_CHARS`** = `50000`

**`_TTS_RETRY_STATUSES`** = `frozenset({408, 425, 429, 500, 502, 503, 504, 529})`

**`_OPENAI_VOICES`** = `frozenset({'alloy', 'ash', 'ballad', 'coral', 'echo', 'fable', 'nova', 'onyx', 'sage', 'shimmer', 'verse', 'marin', 'ced`

**`_RELEASES_COLLECTION`** = `'desktop_releases'`


## class `TtsSynthesizeRequest(BaseModel)`

- **`text`** = `str`
- **`voice_id`** = `str | None`
- **`instructions`** = `str | None`

## class `ReleaseInfo(BaseModel)`

- **`version`** = `str`
- **`build_number`** = `int`
- **`download_url`** = `str`
- **`manual_download_url`** = `str | None`
- **`ed_signature`** = `str`
- **`published_at`** = `str`
- **`changelog`** = `list[str]`
- **`is_live`** = `bool`
- **`is_critical`** = `bool`
- **`channel`** = `str | None`

## class `CreateReleaseRequest(BaseModel)`

- **`version`** = `str`
- **`build_number`** = `int`
- **`download_url`** = `str`
- **`manual_download_url`** = `str | None`
- **`ed_signature`** = `str`
- **`changelog`** = `list[str]`
- **`is_live`** = `bool`
- **`is_critical`** = `bool`
- **`channel`** = `str | None`

## class `PromoteReleaseRequest(BaseModel)`

- **`doc_id`** = `str`

## Functions

### `async tts_synthesize(request: TtsSynthesizeRequest, uid: str = Depends(get_current_user_uid))`

`@router.post('/v1/tts/synthesize', response_class=StreamingResponse, responses={200: {'description': 'MP3 audio stream.', 'content': {'audio/mpeg': {'schema': {'type': 'string', 'format': 'binary'}}}}})`

### `async get_appcast(platform: str = Query(default='macos'))`

`@router.get('/appcast.xml')`

### `async get_latest_version()`

`@router.get('/updates/latest')`

### `async download_redirect()`

`@router.get('/download')`

### `async create_release(request: CreateReleaseRequest, x_release_secret: str | None = Header(default=None))`

`@router.post('/updates/releases', status_code=201)`

### `async promote_release(request: PromoteReleaseRequest, x_release_secret: str | None = Header(default=None))`

`@router.patch('/updates/releases/promote')`

## Internal functions

### `_is_allowed_openai_voice(voice_id: str) -> bool`

### `_is_valid_voice_name(voice_id: str) -> bool`

### `_release_channel(release: ReleaseInfo) -> str`

### `_manual_download_url(release: ReleaseInfo) -> str`

### `_appcast_xml(releases: list[ReleaseInfo], platform: str) -> str`

### `_release_models() -> list[tuple[str, ReleaseInfo]]`

### `_create_release(request: CreateReleaseRequest) -> str`

### `_promote_release(doc_id: str) -> tuple[str, str]`

### `_release_authorized(secret: str | None) -> bool`

### `async _openai_tts(payload: dict[str, str], api_key: str) -> httpx.Response`

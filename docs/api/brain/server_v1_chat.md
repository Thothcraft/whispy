# `server.v1.chat`

<small>`server/v1/chat.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/chat.py)</small>

Brain v1 chat — context-grounded assistant with voice + files.

``POST /v1/chat`` answers questions using the same bundle the context
builder feeds its map model — the semantic map (entities/relationships/
states with ``confirmed`` flags), recent descriptor aggregates and
scenes — plus optional attachments (images go to the vision model,
text/pdf files are inlined). The reply is a structured "rich answer"
(``answer`` markdown + ``widgets``) the client renders inline; the
response echoes ``context_used`` so the UI can show exactly what the
model was given.

``GET /v1/chat/context`` returns that bundle on its own — the answer
to "what does the model see?" without spending an inference call.

``POST /v1/chat/transcribe`` and ``POST /v1/chat/tts`` proxy the OpenAI
voice APIs (speech→text and text→speech) so keys stay server-side.

Every hosted call is authorized + metered through
``server.inference_auth`` (kinds: ``chat_query``, ``chat_transcribe``,
``chat_tts``).

**`_DEFAULT_MODEL`** = `'gpt-4o-mini'`

**`_ADVANCED_MODEL`** = `'gpt-4o'`

**`_TIER_MODELS`** = `{'4': 'gpt-4o', '5': 'gpt-4.1', '6': 'gpt-5'}`

**`_TIERS`** = `('standard', 'advanced', *_TIER_MODELS)`

**`_WIDE_TIERS`** = `frozenset({'advanced', '5', '6'})`

**`_MAX_HISTORY`** = `12`

**`_MAX_HISTORY_CHARS`** = `2000`

**`_MAX_ATTACHMENTS`** = `5`

**`_MAX_IMAGE_BYTES`** = `8 * 1024 * 1024`

**`_MAX_FILE_CHARS`** = `16000`

**`_MAX_TTS_CHARS`** = `4096`

**`_MAX_AUDIO_BYTES`** = `25 * 1024 * 1024`

**`_TEXT_EXTS`** = `{'.txt', '.md', '.csv', '.tsv', '.json', '.jsonl', '.log', '.py', '.yaml', '.yml', '.xml', '.html', '.ini', '.cfg', '.sq`

**`_CONFIG_ENTITY`** = `'chat:config'`

**`_SYSTEM_PROMPT`** = `'You are the Thothcraft assistant answering questions about the user\'s\nphysical spaces, devices and activity. You rece`


## class `AttachmentIn(BaseModel)`

- **`name`** = `str`
- **`mime`** = `str`
- **`data_b64`** = `str`

## class `ChatMessage(BaseModel)`

- **`role`** = `str`
- **`content`** = `str`

## class `ChatRequest(BaseModel)`

- **`message`** = `str`
- **`history`** = `List[ChatMessage]`
- **`chat_id`** = `str`
- **`attachments`** = `List[AttachmentIn]`
- **`include_context`** = `bool`
- **`model`** = `str`

## class `ChatHistoryIn(BaseModel)`

- **`chat_id`** = `str`
- **`messages`** = `List[ChatMessage]`

## class `TtsRequest(BaseModel)`

- **`text`** = `str`
- **`voice`** = `Optional[str]`

## class `ChatConfig(BaseModel)`

Per-user assistant tuning — what the bundle covers. Persisted on
the ``chat:config`` system entity so the app/hub surfaces stay in
sync; the context payload echoes it under ``config`` and documents
every bound under ``provenance``.

- **`window_s`** = `float`
- **`max_bundle_chars`** = `int`
- **`include_scenes`** = `bool`
- **`include_descriptors`** = `bool`
- **`include_reference`** = `bool`
- **`include_builder`** = `bool`
- **`include_usage`** = `bool`
- **`include_persons_places`** = `bool`

## Functions

### `async chat(body: ChatRequest, current_user: User = Depends(get_scoped_principal('chat:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('')`

Question (+ attachments) → context-grounded rich answer.

### `async get_chat_history(chat_id: str = QueryParam(default='main', min_length=1, max_length=64), limit: int = QueryParam(default=12, ge=1, le=50), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/history')`

Read the shared, account-scoped conversation transcript.

### `async import_chat_history(body: ChatHistoryIn, current_user: User = Depends(get_scoped_principal('chat:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/history')`

One-time import of an existing local transcript, if the shared chat
has no saved turns yet. This lets the web hub migrate its old browser
history without overwriting an app-created transcript.

### `async clear_chat_history(chat_id: str = QueryParam(default='main', min_length=1, max_length=64), current_user: User = Depends(get_scoped_principal('chat:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/history')`

Clear the shared transcript for the selected chat on all clients.

### `async chat_context(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/context')`

The bundle the assistant would be given — what the model sees,
plus ``config`` and ``provenance`` describing every section.

### `async get_chat_config(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/config')`

User's assistant context configuration (see ChatConfig).

### `async put_chat_config(body: ChatConfig, current_user: User = Depends(get_scoped_principal('chat:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/config')`

Persist the user's assistant context configuration.

### `async transcribe(file: UploadFile = File(...), current_user: User = Depends(get_scoped_principal('chat:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/transcribe')`

Audio clip → transcript (OpenAI speech-to-text, proxied).

### `async tts(body: TtsRequest, current_user: User = Depends(get_scoped_principal('chat:write')), db: Session = Depends(get_db)) -> Response`

`@router.post('/tts')`

Text → spoken audio/mpeg (OpenAI text-to-speech, proxied).

## Internal functions

### `_load_config(db: Session, user_id: int) -> ChatConfig`

### `_chat_context(db: Session, user_id: int, user: Optional[User], now: Optional[float] = None, *, detail: str = 'standard', cfg: Optional[ChatConfig] = None) -> Dict[str, Any]`

The evidence bundle behind an answer — semantic map + fresh
descriptor aggregates + builder status + quota. Identical inputs to
the context builder's own bundle so the assistant sees what the map
sees. ``advanced`` widens every cap — more descriptor groups, more
scenes and the builder's last proposal — for the bigger model.
Per-user ``cfg`` sets the evidence window and section toggles; the
result echoes it plus a ``provenance`` block naming every section
the model was actually shown.

### `_b64_bytes(att: AttachmentIn) -> bytes`

### `_pdf_text(data: bytes) -> str`

### `_attachment_parts(att: AttachmentIn) -> Tuple[List[Dict[str, Any]], str]`

One attachment → (OpenAI content parts, receipt note).

### `_model_for_tier(tier: str) -> str`

Slider tier → concrete model id, env-overridable per tier
(``CHAT_MODEL``, ``CHAT_MODEL_ADVANCED``). Unknown → 422.

### `_openai_answer(messages: List[Dict[str, Any]], *, tier: str = 'standard', usage_out: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

One structured completion → parsed rich answer.

### `_openai_transcribe(filename: str, data: bytes, mime: str) -> str`

### `_openai_tts(text: str, voice: str) -> bytes`

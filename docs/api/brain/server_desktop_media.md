# `server.desktop_media`

<small>`server/desktop_media.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/desktop_media.py)</small>

Serve the desktop apps' capture and speech contracts using local models.

**`MAX_AUDIO`** = `8 * 1024 * 1024`


## class `SpeechRequest(BaseModel)`

- **`text`** = `str`

## class `CapturedConversation(BaseModel)`

- **`started_at`** = `datetime | None`
- **`finished_at`** = `datetime | None`
- **`transcript_segments`** = `list[dict]`
- **`client_session_id`** = `str | None`

## Functions

### `local_owner(user: User = Depends(get_current_user)) -> User`

### `wav_pcm(body, rate, channels)`

### `wire_segments(audio, offset = 0)`

### `async transcribe(request: Request, _user: User = Depends(local_owner))`

`@router.post('/v2/voice-message/transcribe')`

### `read_aloud(request: SpeechRequest, _user: User = Depends(local_owner))`

`@router.post('/v1/tts/synthesize')`

### `record(db, user, identity, started, finished, segments)`

### `capture_conversation(capture: CapturedConversation, user: User = Depends(local_owner), db: Session = Depends(get_db))`

`@router.post('/v1/conversations/from-segments')`

### `async listen(websocket: WebSocket, sample_rate: int = 16000, channels: int = 1)`

`@router.websocket('/v2/voice-message/transcribe-stream')` `@router.websocket('/v4/listen')`

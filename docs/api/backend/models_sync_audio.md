# `models.sync_audio`

<small>`models/sync_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/sync_audio.py)</small>

## class `AudioPrecacheResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `Optional[str]`
- **`audio_file_count`** = `Optional[int]`

## class `AudioFileUrlInfo(BaseModel)`

- **`id`** = `str`
- **`status`** = `str`
- **`signed_url`** = `Optional[str]`
- **`content_type`** = `Optional[str]`
- **`duration`** = `float`

## class `ConversationAudioSpanInfo(BaseModel)`

- **`file_id`** = `str`
- **`wall_offset`** = `float`
- **`artifact_offset`** = `float`
- **`len`** = `float`

## class `ConversationAudioUrlInfo(BaseModel)`

- **`status`** = `str`
- **`signed_url`** = `Optional[str]`
- **`content_type`** = `Optional[str]`
- **`duration`** = `Optional[float]`
- **`captured_duration`** = `Optional[float]`
- **`spans`** = `List[ConversationAudioSpanInfo]`

## class `AudioUrlsResponse(BaseModel)`

- **`audio_files`** = `List[AudioFileUrlInfo]`
- **`conversation_audio`** = `Optional[ConversationAudioUrlInfo]`
- **`poll_after_ms`** = `Optional[int]`

# `models.audio_file`

<small>`models/audio_file.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/audio_file.py)</small>

## class `ChunkSpan(BaseModel)`

One contiguous stretch of stored PCM, in wall-epoch seconds.

- **`start`** = `float`
- **`end`** = `float`

## class `AudioFile(BaseModel)`

- **`recording_id`** = `Optional[str]`
- **`recording_file_id`** = `Optional[str]`
- **`id`** = `str`
- **`source_fingerprint`** = `Optional[str]`
- **`uid`** = `str`
- **`conversation_id`** = `str`
- **`chunk_timestamps`** = `List[float]`
- **`provider`** = `str`
- **`started_at`** = `Optional[datetime]`
- **`duration`** = `float`
- **`chunk_spans`** = `Optional[List[ChunkSpan]]`
- **`playback_start`** = `Optional[float]`

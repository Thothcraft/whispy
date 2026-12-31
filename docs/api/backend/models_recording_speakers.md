# `models.recording_speakers`

<small>`models/recording_speakers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/recording_speakers.py)</small>

Recording speaker edits, shared by episode and conversation entry points.

## class `RecordingTranscriptSegment(TranscriptSegment)`

- **`stream_speaker`** = `str`

## class `RecordingTranscriptMember(BaseModel)`

- **`id`** = `str`
- **`recording_offset_seconds`** = `float`
- **`transcript_segments`** = `list[RecordingTranscriptSegment]`

## class `RecordingTranscriptResponse(BaseModel)`

- **`coverage`** = `Literal['complete', 'partial']`
- **`enabled`** = `bool`
- **`episode_id`** = `Optional[str]`
- **`conversations`** = `list[RecordingTranscriptMember]`

## class `RecordingVoice(BaseModel)`

- **`speaker_id_scope`** = `str`
- **`stream_speaker`** = `str`

## class `RecordingSelection(BaseModel)`

- **`conversation_id`** = `str`
- **`segment_ids`** = `list[str]`
- **`speaker_id`** = `Optional[int]`
- **`voice`** = `Optional[RecordingVoice]`

## class `RecordingSpeakerRequest(BaseModel)`

- **`person_id`** = `Optional[str]`
- **`is_user`** = `bool`
- **`selections`** = `list[RecordingSelection]`
- **`voice`** = `Optional[RecordingVoice]`
- **`whole_recording`** = `bool`
- **`use_for_speech_training`** = `bool`

### `one_identity(self)`

`@model_validator(mode='after')`

## class `RecordingMemberCount(BaseModel)`

- **`conversation_id`** = `str`
- **`applied_count`** = `int`
- **`error`** = `Optional[str]`

## class `RecordingSpeakerResponse(BaseModel)`

- **`coverage`** = `Literal['complete', 'partial']`
- **`episode_id`** = `Optional[str]`
- **`conversations`** = `list[RecordingMemberCount]`
- **`applied_count`** = `int`

## class `RecordingStaleDetail(BaseModel)`

- **`code`** = `Literal['stale_speaker']`
- **`message`** = `str`

## class `RecordingSpeakerConflict(BaseModel)`

- **`detail`** = `Literal['recording_speaker_rename_disabled'] | RecordingStaleDetail`

## class `RecordingSpeakerLimit(BaseModel)`

- **`detail`** = `Literal['recording_speaker_limit_exceeded']`

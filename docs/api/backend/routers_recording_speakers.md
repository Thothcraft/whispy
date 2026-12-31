# `routers.recording_speakers`

<small>`routers/recording_speakers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/recording_speakers.py)</small>

Recording-wide speaker naming, available without episode cohort admission.

## Functions

### `edit(uid, conversation_id, body, background_tasks, *, episode_id = None)`

### `get_recording_speakers(conversation_id: str, uid: str = Depends(auth.get_current_user_uid), channel: str | None = Header(None, alias=APP_CHANNEL_HEADER))`

`@router.get('/v1/conversations/{conversation_id}/recording-speakers', response_model=RecordingTranscriptResponse, responses={413: {'model': RecordingSpeakerLimit, 'description': 'Recording exceeds the member or segment limit'}})`

### `assign_recording_speakers(conversation_id: str, body: RecordingSpeakerRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/recording-speakers', response_model=RecordingSpeakerResponse, responses={409: {'model': RecordingSpeakerConflict, 'description': 'Recording rename disabled or speaker selection stale'}, 413: {'model': RecordingSpeakerLimit, 'description': 'Recording exceeds the member or segment limit'}})`

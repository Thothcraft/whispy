# `routers.speaker_labels`

<small>`routers/speaker_labels.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/speaker_labels.py)</small>

## Functions

### `reject_speaker_label(conversation_id: str, speaker_id: int, data: RejectSpeakerRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/conversations/{conversation_id}/speakers/{speaker_id}/reject', response_model=Conversation, tags=['conversations'])`

### `async get_person_voice_matches(person_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/people/{person_id}/voice-matches', response_model=VoiceMatchesResponse, tags=['v1'])`

## Internal functions

### `_valid_document_id(value: str) -> bool`

Keep legacy IDs intact; reject only invalid Firestore document shapes.

Storage limits: https://docs.cloud.google.com/firestore/quotas
Imported Datastore numeric IDs use the documented __id[0-9]+__ form.

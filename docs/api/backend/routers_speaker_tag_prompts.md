# `routers.speaker_tag_prompts`

<small>`routers/speaker_tag_prompts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/speaker_tag_prompts.py)</small>

Speaker tag prompts ("Was this you?" / "Who is this?") and voice-profile preferences.

## Functions

### `get_speaker_tag_prompts(uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'speaker_tag_prompts:list')), owner_excerpt: bool = Query(default=False))`

`@router.get('/v1/speaker-tag-prompts', tags=['speaker-tag-prompts'], response_model=SpeakerTagPromptsResponse)`

Today's small set of voices to confirm, from conversations in the last 48 hours.

### `mark_speaker_tag_prompts_shown(data: SpeakerTagPromptsShownRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/speaker-tag-prompts/shown', tags=['speaker-tag-prompts'], response_model=SpeakerTagPromptsShownResponse)`

The client displayed a set; starts the once-a-day cooldown.

### `dismiss_speaker_tag_prompts(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/speaker-tag-prompts/dismiss', tags=['speaker-tag-prompts'], status_code=204)`

The user closed a set without answering; repeated dismissals slow the prompts down.

### `answer_speaker_tag_prompt(data: SpeakerTagPromptAnswerRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'speaker_tag_prompts:answer')))`

`@router.post('/v1/speaker-tag-prompts/answer', tags=['speaker-tag-prompts'], response_model=SpeakerTagPromptAnswerResponse)`

### `get_speaker_tag_prompt_clip(conversation_id: str = Query(min_length=1, max_length=128), start: float = Query(ge=0), end: float = Query(gt=0), prompt_id: str | None = Query(default=None, max_length=64), evidence_id: str | None = Query(default=None, max_length=64), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'speaker_tag_prompts:clip')))`

`@router.get('/v1/speaker-tag-prompts/clip', tags=['speaker-tag-prompts'], response_model=SpeakerTagPromptClip)`

A short clip of the user's own stored conversation audio (base64 WAV, at most 12 s).

### `get_ignored_voices(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/speaker-tag-prompts/ignored-voices', tags=['speaker-tag-prompts'], response_model=IgnoredVoicesResponse)`

Voices the user marked Not a Person, newest first.

### `restore_ignored_voice(conversation_id: str, speaker_id: int, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/speaker-tag-prompts/ignored-voices/{conversation_id}/{speaker_id}', tags=['speaker-tag-prompts'], status_code=204)`

Undo Not a Person: Omi may ask about this voice again.

### `get_voice_profile_settings(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/users/voice-profile-settings', tags=['v1'], response_model=VoiceProfileSettings)`

### `update_voice_profile_settings(data: VoiceProfileSettingsUpdate, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/users/voice-profile-settings', tags=['v1'], response_model=VoiceProfileSettings)`

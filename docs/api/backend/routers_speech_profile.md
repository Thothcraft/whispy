# `routers.speech_profile`

<small>`routers/speech_profile.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/speech_profile.py)</small>

## class `HasSpeechProfileResponse(BaseModel)`

- **`has_profile`** = `bool`

## class `SpeechProfileResponse(BaseModel)`

- **`url`** = `Optional[str]`

## class `SpeechProfileUploadResponse(BaseModel)`

- **`url`** = `str`

## class `SpeechProfileMutationResponse(BaseModel)`

- **`status`** = `str`

## class `SpeechProfileStatusResponse(BaseModel)`

- **`has_profile`** = `bool`
- **`duration_seconds`** = `float`
- **`sample_count`** = `int`
- **`url`** = `Optional[str]`

## class `SttAvailabilityResponse(BaseModel)`

- **`available`** = `bool`

## Functions

### `has_speech_profile(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v3/speech-profile', tags=['v3'], response_model=HasSpeechProfileResponse)`

### `get_speech_profile_stt_availability(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v3/speech-profile/stt-availability', tags=['v3'], response_model=SttAvailabilityResponse)`

Pre-flight check the client uses before entering the recording UI, so a
known-down streaming primary (whichever provider STT_SERVICE_MODELS
currently leads with) surfaces as an upfront error dialog instead of a
dead recording screen with no questions/progress.

### `get_speech_profile(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v4/speech-profile', tags=['v3'], response_model=SpeechProfileResponse)`

### `get_speech_profile_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v3/speech-profile/status', tags=['v3'], response_model=SpeechProfileStatusResponse)`

Consolidated speech-profile status for the settings UI.

Folds together data split across GET /v3/speech-profile (existence), GET
/v4/speech-profile (url), and GET /v3/speech-profile/expand (extra sample
recordings), plus the cached duration written on upload.

### `upload_profile(file: UploadFile, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v3/upload-audio', tags=['v3'], response_model=SpeechProfileUploadResponse)` `@max_part_size(SPEECH_PROFILE_MAX_PART_SIZE)`

### `delete_extra_speech_profile_sample(memory_id: str, segment_idx: int, person_id: Optional[str] = None, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v3/speech-profile/expand', tags=['v3'], response_model=SpeechProfileMutationResponse)`

### `get_extra_speech_profile_samples(person_id: Optional[str] = None, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v3/speech-profile/expand', tags=['v3'], response_model=List[str])`

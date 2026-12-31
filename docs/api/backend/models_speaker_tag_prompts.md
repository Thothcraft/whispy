# `models.speaker_tag_prompts`

<small>`models/speaker_tag_prompts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/speaker_tag_prompts.py)</small>

Wire models for speaker tag prompts ("Was this you?" / "Who is this?").

## class `SpeakerTagPromptKind(str, Enum)`

- **`owner_check`** = `'owner_check'`
- **`confirm_person`** = `'confirm_person'`
- **`identify`** = `'identify'`

## class `SpeakerTagPromptOrigin(str, Enum)`

What the system believed about the voice before asking.

- **`auto_user`** = `'auto_user'`
- **`auto_person`** = `'auto_person'`
- **`unnamed`** = `'unnamed'`

## class `SpeakerTagPromptAnswer(str, Enum)`

- **`me`** = `'me'`
- **`not_me`** = `'not_me'`
- **`person`** = `'person'`
- **`new_person`** = `'new_person'`
- **`someone_else`** = `'someone_else'`
- **`skip`** = `'skip'`
- **`not_a_person`** = `'not_a_person'`

## class `SpeakerTagPromptQualityOutcome(str, Enum)`

Bounded, privacy-safe quality label derived from one answer.

Auto-labels the user reviewed yield precision (confirmed vs rejected);
unnamed voices the user names yield misses (recall gaps).

- **`owner_auto_confirmed`** = `'owner_auto_confirmed'`
- **`owner_auto_rejected`** = `'owner_auto_rejected'`
- **`owner_missed`** = `'owner_missed'`
- **`owner_unmatched_not_owner`** = `'owner_unmatched_not_owner'`
- **`person_auto_confirmed`** = `'person_auto_confirmed'`
- **`person_auto_corrected`** = `'person_auto_corrected'`
- **`person_missed_known`** = `'person_missed_known'`
- **`person_not_enrolled`** = `'person_not_enrolled'`
- **`unknown_voice`** = `'unknown_voice'`
- **`skipped`** = `'skipped'`

## class `SpeakerTagCandidate(BaseModel)`

A person the card offers for this voice, best first.

- **`person_id`** = `str`
- **`name`** = `str`
- **`match_level`** = `Optional[int]`
- **`pinned`** = `bool`

## class `SpeakerTagPrompt(BaseModel)`

- **`id`** = `str`
- **`kind`** = `SpeakerTagPromptKind`
- **`origin`** = `SpeakerTagPromptOrigin`
- **`conversation_id`** = `str`
- **`conversation_title`** = `str`
- **`conversation_started_at`** = `Optional[datetime]`
- **`speaker_id`** = `int`
- **`segment_ids`** = `List[str]`
- **`clip_start`** = `float`
- **`clip_end`** = `float`
- **`evidence_id`** = `Optional[str]`
- **`receipt_generation`** = `Optional[int]`
- **`speaker_id_scope`** = `Optional[str]`
- **`audio_capture_run`** = `Optional[int]`
- **`excerpt`** = `str`
- **`suggested_person_id`** = `Optional[str]`
- **`suggested_person_name`** = `Optional[str]`
- **`suggested_person_ids`** = `List[str]`
- **`candidates`** = `List[SpeakerTagCandidate]`

## class `SpeakerTagPromptsResponse(BaseModel)`

- **`prompts`** = `List[SpeakerTagPrompt]`
- **`first_time`** = `bool`
- **`save_other_voice_profiles`** = `bool`
- **`status`** = `str`
- **`next_eligible_at`** = `Optional[datetime]`

## class `SpeakerTagPromptsShownRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`prompt_ids`** = `List[str]`
- **`set_shown`** = `bool`

## class `SpeakerTagPromptsShownResponse(BaseModel)`

- **`first_time`** = `bool`

## class `SpeakerTagPromptAnswerRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`prompt_id`** = `str`
- **`kind`** = `SpeakerTagPromptKind`
- **`origin`** = `SpeakerTagPromptOrigin`
- **`conversation_id`** = `str`
- **`speaker_id`** = `int`
- **`segment_ids`** = `List[str]`
- **`answer`** = `SpeakerTagPromptAnswer`
- **`person_id`** = `Optional[str]`
- **`name`** = `Optional[str]`
- **`suggested_person_id`** = `Optional[str]`
- **`first_time`** = `bool`
- **`evidence_id`** = `Optional[str]`

## class `SpeakerTagPromptSegmentIdentity(BaseModel)`

- **`id`** = `str`
- **`is_user`** = `bool`
- **`person_id`** = `Optional[str]`

## class `SpeakerTagPromptAnswerResponse(BaseModel)`

- **`status`** = `str`
- **`person_id`** = `Optional[str]`
- **`quality_outcome`** = `SpeakerTagPromptQualityOutcome`
- **`voice_sample_queued`** = `bool`
- **`conversation_id`** = `Optional[str]`
- **`segment_identities`** = `List[SpeakerTagPromptSegmentIdentity]`

## class `IgnoredVoice(BaseModel)`

A voice the user marked Not a Person; Omi does not ask about it again.

- **`conversation_id`** = `str`
- **`speaker_id`** = `int`
- **`ignored_at`** = `datetime`
- **`conversation_title`** = `str`
- **`conversation_started_at`** = `Optional[datetime]`

## class `IgnoredVoicesResponse(BaseModel)`

- **`voices`** = `List[IgnoredVoice]`

## class `SpeakerTagPromptClip(BaseModel)`

A short clip of the user's own stored audio, as base64 WAV (16 kHz mono PCM16).

- **`audio_base64`** = `str`
- **`content_type`** = `str`
- **`duration_seconds`** = `float`

## class `VoiceProfileSettings(BaseModel)`

- **`speaker_tag_prompts_enabled`** = `bool`
- **`save_other_voice_profiles`** = `bool`

## class `VoiceProfileSettingsUpdate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`speaker_tag_prompts_enabled`** = `Optional[bool]`
- **`save_other_voice_profiles`** = `Optional[bool]`
- **`source`** = `Optional[str]`

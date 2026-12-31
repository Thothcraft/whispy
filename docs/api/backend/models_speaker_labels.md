# `models.speaker_labels`

<small>`models/speaker_labels.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/speaker_labels.py)</small>

## class `RejectSpeakerRequest(BaseModel)`

- **`kind`** = `Literal['not_me', 'not_person', 'not_a_person']`
- **`person_id`** = `Optional[str]`
- **`segment_ids`** = `Optional[List[str]]`

### `not_person_requires_person_id(self) -> 'RejectSpeakerRequest'`

`@model_validator(mode='after')`

## class `VoiceMatch(BaseModel)`

- **`conversation_id`** = `str`
- **`title`** = `str`
- **`started_at`** = `datetime`
- **`speaker_id`** = `int`
- **`talk_seconds`** = `float`
- **`segment_ids`** = `List[str]`
- **`clip_start`** = `float`
- **`clip_end`** = `float`
- **`match_level`** = `Literal['strong', 'likely']`

## class `VoiceMatchesResponse(BaseModel)`

- **`matches`** = `List[VoiceMatch]`

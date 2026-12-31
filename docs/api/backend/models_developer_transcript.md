# `models.developer_transcript`

<small>`models/developer_transcript.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/developer_transcript.py)</small>

Developer API speech projection preserves captured text alongside corrections.

## class `SimpleTranscriptSegment(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperTranscriptSegment')`
- **`id`** = `Optional[str]`
- **`text`** = `str`
- **`original_text`** = `Optional[str]`
- **`speaker_id`** = `Optional[int]`
- **`speaker_name`** = `Optional[str]`
- **`start`** = `float`
- **`end`** = `float`

### `omit_absent_original(self, handler)`

`@model_serializer(mode='wrap')`

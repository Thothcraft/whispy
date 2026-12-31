# `utils.speech_profile_deletion`

<small>`utils/speech_profile_deletion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speech_profile_deletion.py)</small>

## Functions

### `teaching_segment_ids_for_deleted_sample(person: Optional[dict], conversation_id: str) -> list[str]`

Segment ids whose teaching profile should be dropped with this sample.

Deleting the audio blob alone leaves the stored embedding in place, so the
next tagged segment never replaces the profile (#5084).

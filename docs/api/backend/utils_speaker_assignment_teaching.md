# `utils.speaker_assignment_teaching`

<small>`utils/speaker_assignment_teaching.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_assignment_teaching.py)</small>

Background voice-learning orchestration for manual speaker assignments.

After a successful assignment the router hands scheduling here so the route
stays slim: retire superseded sample blobs and run the durable learning-job
coordinator for the work the assignment transaction committed. All policy
stays in the underlying functions; this module only decides what a
successful assignment may schedule.

## class `_RecordingAssignmentOptions(TypedDict)` *(internal)*

- **`expected_voices`** = `Optional[dict]`
- **`decided_at`** = `Optional[str]`
- **`recording_voice_defaults`** = `bool`

## Functions

### `commit_manual_assignment(uid: str, conversation_id: str, *, person_id: Optional[str], is_user: bool, segment_ids: Optional[List[str]] = None, speaker_id: Optional[int] = None, segment_index: Optional[int] = None, use_for_speech_training: bool = True, rejection: Optional[dict] = None, time_range: Optional[tuple[float, float]] = None, background_tasks: Any = None, expected_voices: Optional[dict] = None, decided_at: Optional[str] = None, recording_voice_defaults: bool = False)`

The assignment transaction plus the background work it earned, one call.

### `schedule_assignment_teaching(background_tasks: Any, uid: str, conversation_id: str, raw: Mapping[str, Any], resolved: List[str], removed: Sequence[str], *, person_id: Optional[str], is_user: bool, use_for_speech_training: bool) -> None`

Queue every follow-up sample task one committed manual assignment earned.

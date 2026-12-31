# `utils.conversations.meeting_treatment`

<small>`utils/conversations/meeting_treatment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_treatment.py)</small>

Authoritative meeting-treatment policy for finalized conversations.

**`MIN_MEETING_DURATION_SECONDS`** = `5 * 60`

**`MIN_TRANSCRIBED_SPEECH_SECONDS`** = `60`


## class `MeetingTreatmentVerdict(NamedTuple)`

- **`eligible`** = `bool`
- **`reason`** = `MeetingTreatmentReason`
- **`duration_s`** = `float`
- **`dedup_speech_s`** = `float`

## Functions

### `deduplicated_transcribed_speech_seconds(segments: Iterable[Any]) -> float`

Return the union of non-empty transcript intervals.

Desktop can transcribe the remote party through both the microphone and the
system-audio tap. Those streams frequently emit twins at the same start
time, so summing segment durations would count the same speech twice.
Taking the interval union also handles partially overlapping twins.

### `meeting_treatment_verdict(conversation: Any) -> MeetingTreatmentVerdict`

Return the auditable final meeting-treatment decision and its inputs.

### `is_meeting_treatment_eligible(conversation: Any) -> bool`

Compatibility wrapper around the single auditable verdict policy.

## Internal functions

### `_value(item: Any, name: str, default: Any = None) -> Any`

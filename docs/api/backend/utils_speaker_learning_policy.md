# `utils.speaker_learning_policy`

<small>`utils/speaker_learning_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_learning_policy.py)</small>

Pure planning for pooled person voice-learning clips.

Decides which transcript segments may teach a person, and how much clean speech
they contribute, without touching storage, STT or Firestore. Capture scopes
(`speaker_id_scope`) isolate competing transcripts of the same audio: purity is
judged only inside the candidate's own scope, while pooled wall time is counted
as the union of selected intervals across whatever scopes were authorized.

**`TEACHING_MIN_TOTAL_SECONDS`** = `10.0`

**`TEACHING_MAX_TOTAL_SECONDS`** = `30.0`

**`TEACHING_MAX_INTERVALS`** = `12`

**`TEACHING_CANDIDATE_LIMIT`** = `200`

**`TEACHING_CLIP_MAX_SECONDS`** = `10.0`

**`TEACHING_CLIP_MIN_SECONDS`** = `1.0`

**`_OUTCOME_STATES`** = `{'stored': 'learned', 'disabled': 'disabled', 'insufficient_speech': 'needs_more_speech'}`


## class `PooledClipPlan`

Chronological clip windows (conversation-relative seconds) for one teaching attempt.

Decorators: `dataclass(frozen=True)`

- **`intervals`** = `List[Tuple[float, float]]`
- **`contributors`** = `List[List[Mapping[str, Any]]]`
- **`total_seconds`** = `float`
- **`contaminated`** = `bool`

## Functions

### `learning_state_for_outcome(outcome: str) -> str`

### `segment_scope(segment: Mapping[str, Any]) -> Optional[str]`

### `segment_identity(segment: Mapping[str, Any]) -> Tuple[Any, Any, bool]`

### `segment_group(segment: Mapping[str, Any]) -> Tuple[Any, Any]`

### `clip_window(segment: Mapping[str, Any]) -> Optional[Tuple[float, float]]`

### `merge_intervals(intervals: List[Tuple[float, float]]) -> List[Tuple[float, float]]`

### `union_seconds(intervals: List[Tuple[float, float]]) -> float`

### `winning_receipt_decision(receipt: Mapping[str, Any], segment: Mapping[str, Any]) -> Optional[Mapping[str, Any]]`

The receipt decision that governs teaching from ``segment``, or None.

A merged conversation reuses numeric speaker ids across capture scopes, so a
speaker-level entry stamped with a scope covers only segments in that scope:
without this a label carried into one scope would authorize another scope's audio.
Conversation-wide resolution rewrites every segment to a ``conversation:`` scope
while keeping the explicit label, so a hand-made entry (never a carried one) still
governs there; the segment's own label is rechecked by every caller.

### `decision_authorizes_training(decision: Optional[Mapping[str, Any]], person_id: str) -> bool`

### `authorized_teaching_segments(conversation: Mapping[str, Any], person_id: str) -> List[Mapping[str, Any]]`

Segments the winning manual receipt decision currently authorizes for teaching ``person_id``.

### `receipt_names_person(receipt: Mapping[str, Any], person_id: str) -> bool`

### `plan_pooled_intervals(candidates: List[Mapping[str, Any]], all_segments: List[Mapping[str, Any]], allowed_source_ids: Optional[set] = None) -> PooledClipPlan`

Select disjoint clean windows for one voice, longest candidates first.

A candidate is dropped when a genuinely different identity overlaps its
window inside the same capture scope, or when ``allowed_source_ids`` is
given and an overlapping same-identity segment's id is not authorized
(a same-voice turn without a training receipt may not ride along as
source audio). Intervals are center-cropped to the clip cap; clean time
is the union of selected windows (overlaps counted once, gaps never
counted).

## Internal functions

### `_placed(segment: Mapping[str, Any]) -> bool`

### `_overlaps(segment: Mapping[str, Any], start: float, end: float) -> bool`

### `_decision_authorizes(decision: Mapping[str, Any], person_id: str) -> bool`

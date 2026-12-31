# `models.fair_use`

<small>`models/fair_use.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/fair_use.py)</small>

## class `FairUseStage(str, Enum)`

Graduated enforcement stages.

- **`NONE`** = `'none'`
- **`WARNING`** = `'warning'`
- **`THROTTLE`** = `'throttle'`
- **`RESTRICT`** = `'restrict'`

## class `UsageType(str, Enum)`

Types of detected non-personal usage.

- **`NONE`** = `'none'`
- **`AUDIOBOOK`** = `'audiobook'`
- **`PODCAST`** = `'podcast'`
- **`PRERECORDED`** = `'prerecorded'`
- **`TV_MOVIE`** = `'tv_movie'`
- **`COMMERCIAL`** = `'commercial'`
- **`UNKNOWN`** = `'unknown'`
- **`FREE_EXHAUSTED`** = `'free_exhausted'`

## class `SoftCapTrigger(str, Enum)`

Which rolling window triggered the soft cap.

- **`DAILY`** = `'daily'`
- **`THREE_DAY`** = `'3day'`
- **`WEEKLY`** = `'weekly'`

## class `ClassifierEvidence(BaseModel)`

Evidence from a single conversation flagged by the LLM classifier.

- **`conversation_id`** = `str`
- **`title`** = `str`
- **`category`** = `str`
- **`reason`** = `str`

## class `ClassifierResult(BaseModel)`

Result from the LLM fair-use classifier.

- **`model`** = `str`
- **`prompt_version`** = `str`
- **`misuse_score`** = `float`
- **`usage_type`** = `UsageType`
- **`confidence`** = `float`
- **`evidence`** = `List[ClassifierEvidence]`

## class `FairUseState(BaseModel)`

Per-user fair use enforcement state. Stored at users/{uid}/fair_use_state/current.

- **`stage`** = `FairUseStage`
- **`violation_count_7d`** = `int`
- **`violation_count_30d`** = `int`
- **`last_violation_at`** = `Optional[datetime]`
- **`throttle_until`** = `Optional[datetime]`
- **`warning_until`** = `Optional[datetime]`
- **`stage_entered_at`** = `Optional[datetime]`
- **`restrict_until`** = `Optional[datetime]`
- **`last_classifier_score`** = `float`
- **`last_classifier_type`** = `UsageType`
- **`updated_at`** = `datetime`

## class `FairUseEvent(BaseModel)`

A single fair-use violation event. Stored at users/{uid}/fair_use_events/{event_id}.

- **`created_at`** = `datetime`
- **`session_id`** = `str`
- **`trigger`** = `SoftCapTrigger`
- **`window_speech_ms`** = `dict[str, int]`
- **`thresholds_ms`** = `dict[str, int]`
- **`classifier`** = `Optional[ClassifierResult]`
- **`enforcement_action`** = `str`
- **`previous_stage`** = `FairUseStage`
- **`new_stage`** = `FairUseStage`
- **`admin_notes`** = `str`
- **`resolved`** = `bool`
- **`resolved_at`** = `Optional[datetime]`
- **`resolved_by`** = `str`

## class `FairUseUserSummary(BaseModel)`

Summary for admin dashboard.

- **`uid`** = `str`
- **`stage`** = `FairUseStage`
- **`violation_count_7d`** = `int`
- **`violation_count_30d`** = `int`
- **`last_violation_at`** = `Optional[datetime]`
- **`last_classifier_score`** = `float`
- **`last_classifier_type`** = `UsageType`
- **`speech_hours_today`** = `float`
- **`speech_hours_7d`** = `float`

## Internal functions

### `_utc_now() -> datetime`

# `models.goal`

<small>`models/goal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/goal.py)</small>

Canonical goal contracts with released-client compatibility fields.

## class `GoalType(str, Enum)`

- **`boolean`** = `'boolean'`
- **`scale`** = `'scale'`
- **`numeric`** = `'numeric'`

## class `GoalStatus(str, Enum)`

- **`background`** = `'background'`
- **`focused`** = `'focused'`
- **`paused`** = `'paused'`
- **`achieved`** = `'achieved'`
- **`abandoned`** = `'abandoned'`

## class `GoalSource(str, Enum)`

- **`user`** = `'user'`
- **`ai_suggested`** = `'ai_suggested'`
- **`imported`** = `'imported'`

## class `GoalRelationshipDisposition(str, Enum)`

- **`retain`** = `'retain'`
- **`detach`** = `'detach'`

## class `GoalMetric(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', allow_inf_nan=False)`
- **`type`** = `GoalType`
- **`current`** = `float`
- **`target`** = `float`
- **`min`** = `Optional[float]`
- **`max`** = `Optional[float]`
- **`unit`** = `Optional[str]`

### `validate_bounds(self)`

`@model_validator(mode='after')`

## class `GoalCreate(BaseModel)`

Canonical create shape with explicit compatibility for released request fields.

- **`model_config`** = `ConfigDict(extra='forbid', allow_inf_nan=False)`
- **`title`** = `str`
- **`desired_outcome`** = `Optional[str]`
- **`why_it_matters`** = `Optional[str]`
- **`success_criteria`** = `list[str]`
- **`horizon_at`** = `Optional[datetime]`
- **`status`** = `GoalStatus`
- **`metric`** = `Optional[GoalMetric]`
- **`source`** = `GoalSource`
- **`goal_type`** = `Optional[GoalType]`
- **`target_value`** = `Optional[float]`
- **`current_value`** = `Optional[float]`
- **`min_value`** = `Optional[float]`
- **`max_value`** = `Optional[float]`
- **`unit`** = `Optional[str]`

### `normalize_legacy_description(cls, value: object) -> object`

`@model_validator(mode='before')` `@classmethod`

Promote the released `description` field without overriding its canonical replacement.

### `normalize_legacy_source(cls, value: object) -> object`

`@field_validator('source', mode='before')` `@classmethod`

Normalize source values emitted by released desktop clients.

### `normalize_legacy_metric(self)`

`@model_validator(mode='after')`

## class `GoalUpdate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', allow_inf_nan=False)`
- **`title`** = `Optional[str]`
- **`desired_outcome`** = `Optional[str]`
- **`why_it_matters`** = `Optional[str]`
- **`success_criteria`** = `Optional[list[str]]`
- **`horizon_at`** = `Optional[datetime]`
- **`metric`** = `Optional[GoalMetric]`
- **`clear_metric`** = `bool`
- **`target_value`** = `Optional[float]`
- **`current_value`** = `Optional[float]`
- **`min_value`** = `Optional[float]`
- **`max_value`** = `Optional[float]`
- **`unit`** = `Optional[str]`

### `protect_required_fields(self)`

`@model_validator(mode='after')`

## class `GoalFocusRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`replacement_goal_id`** = `Optional[StableId]`
- **`focus_rank`** = `Optional[int]`

## class `GoalLifecycleRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`status`** = `GoalStatus`
- **`relationship_disposition`** = `GoalRelationshipDisposition`

### `validate_terminal_status(self)`

`@model_validator(mode='after')`

## class `GoalProgressEventKind(str, Enum)`

- **`evidence`** = `'evidence'`
- **`metric_update`** = `'metric_update'`
- **`milestone`** = `'milestone'`
- **`status_change`** = `'status_change'`

## class `GoalProgressEventCreate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`kind`** = `GoalProgressEventKind`
- **`summary`** = `str`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`metric`** = `Optional[GoalMetric]`

## class `GoalProgressEvent(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`event_id`** = `StableId`
- **`goal_id`** = `StableId`
- **`sequence`** = `int`
- **`kind`** = `GoalProgressEventKind`
- **`summary`** = `str`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`metric`** = `Optional[GoalMetric]`
- **`created_at`** = `datetime`

## class `GoalResponse(BaseModel)`

Canonical response plus non-null aliases required by released clients.

- **`id`** = `StableId`
- **`goal_id`** = `StableId`
- **`title`** = `str`
- **`desired_outcome`** = `str`
- **`why_it_matters`** = `Optional[str]`
- **`success_criteria`** = `list[str]`
- **`horizon_at`** = `Optional[datetime]`
- **`status`** = `GoalStatus`
- **`focus_rank`** = `Optional[int]`
- **`metric`** = `Optional[GoalMetric]`
- **`source`** = `GoalSource`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`ended_at`** = `Optional[datetime]`
- **`latest_progress_sequence`** = `int`
- **`goal_type`** = `str`
- **`target_value`** = `float`
- **`current_value`** = `float`
- **`min_value`** = `float`
- **`max_value`** = `float`
- **`unit`** = `Optional[str]`
- **`is_active`** = `bool`
- **`advice`** = `Optional[str]`

## class `GoalHistoryEntryResponse(BaseModel)`

- **`date`** = `str`
- **`value`** = `float`
- **`recorded_at`** = `datetime`

## class `GoalDeleteResponse(BaseModel)`

- **`success`** = `bool`
- **`deleted_id`** = `str`

## class `GoalSuggestionResponse(BaseModel)`

- **`suggested_title`** = `str`
- **`suggested_type`** = `str`
- **`suggested_target`** = `float`
- **`suggested_min`** = `float`
- **`suggested_max`** = `float`
- **`reasoning`** = `str`

### `sanitize_suggestion(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

## class `AdviceResponse(BaseModel)`

- **`advice`** = `str`

## Functions

### `sanitize_suggestion_dict(data: Any) -> dict[str, Any]`

Sanitize and clamp a goal suggestion dictionary, ensuring numeric targets and bounds are finite floats.

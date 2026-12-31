# `models.review`

<small>`models/review.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/review.py)</small>

Review v1 wire contract shared with the mobile client.

## class `PersonRef(BaseModel)`

- **`person_id`** = `str`
- **`name`** = `str`
- **`organization`** = `Optional[str]`

## class `EntityRef(BaseModel)`

- **`entity_id`** = `str`
- **`type`** = `EntityType`
- **`name`** = `str`

## class `EntitySummary(EntityRef)`

- **`subtitle`** = `Optional[str]`
- **`conversation_count`** = `int`
- **`signals`** = `list[str]`

## class `ReviewEvidence(BaseModel)`

- **`quote`** = `str`
- **`speaker_label`** = `Optional[str]`
- **`at`** = `Optional[datetime]`
- **`conversation_id`** = `Optional[str]`
- **`conversation_title`** = `Optional[str]`

## class `TranscriptLine(BaseModel)`

- **`speaker_label`** = `str`
- **`text`** = `str`
- **`at`** = `Optional[datetime]`
- **`is_target`** = `bool`

## class `SpeakerItem(BaseModel)`

- **`prompt_id`** = `str`
- **`conversation_id`** = `str`
- **`conversation_title`** = `str`
- **`start`** = `float`
- **`end`** = `float`
- **`candidates`** = `list[PersonRef]`
- **`affected_conversation_count`** = `int`
- **`context`** = `list[TranscriptLine]`

## class `TaskItem(BaseModel)`

- **`candidate_id`** = `str`
- **`description`** = `str`
- **`due_at`** = `Optional[datetime]`
- **`workstream_id`** = `Optional[str]`
- **`workstream_title`** = `Optional[str]`
- **`evidence`** = `Optional[ReviewEvidence]`

## class `SamePersonItem(BaseModel)`

- **`left`** = `EntitySummary`
- **`right`** = `EntitySummary`
- **`reason`** = `str`

## class `SpellingContextSegment(BaseModel)`

- **`text`** = `str`
- **`speaker_label`** = `Optional[str]`
- **`is_user`** = `bool`

## class `SpellingContext(BaseModel)`

- **`conversation_title`** = `str`
- **`conversation_date`** = `Optional[datetime]`
- **`segments`** = `list[SpellingContextSegment]`
- **`main_index`** = `int`
- **`quote_start`** = `Optional[int]`
- **`quote_end`** = `Optional[int]`

## class `SpellingQuestionPayload(BaseModel)`

- **`term_id`** = `str`
- **`options`** = `list[str]`
- **`allow_custom`** = `bool`

## class `SpellingItem(SpellingQuestionPayload)`

- **`context`** = `Optional[SpellingContext]`

## class `AgentProposalItem(BaseModel)`

- **`target_label`** = `str`
- **`other_label`** = `Optional[str]`
- **`target_content`** = `Optional[str]`
- **`other_content`** = `Optional[str]`
- **`edit`** = `Optional[Edit]`
- **`operation`** = `Optional[HarnessEdit | MemoryHygieneEdit]`
- **`vocabulary`** = `Optional[Term]`

### `additive_operation(cls, value)`

`@model_validator(mode='before')` `@classmethod`

### `preserve_existing_wire(self, handler)`

`@model_serializer(mode='wrap')`

### `single_operation(self)`

`@model_validator(mode='after')`

## class `ReviewQuestionBase(BaseModel)`

Shared question payload, without choosing a legacy or Dream evidence contract.

- **`item_id`** = `str`
- **`kind`** = `ReviewKind`
- **`title`** = `str`
- **`created_at`** = `datetime`
- **`speaker`** = `Optional[SpeakerItem]`
- **`task`** = `Optional[TaskItem]`
- **`same_person`** = `Optional[SamePersonItem]`

### `matching_payload(self)`

`@model_validator(mode='after')`

## class `ReviewQuestionPayload(ReviewQuestionBase)`

- **`spelling`** = `Optional[SpellingQuestionPayload]`

## class `ReviewItem(ReviewQuestionBase)`

- **`spelling`** = `Optional[SpellingItem]`
- **`quote`** = `Optional[str]`
- **`source_ref`** = `Optional[str]`

## class `ReviewItemV2(BaseModel)`

- **`item_id`** = `str`
- **`kind`** = `ReviewKindV2`
- **`title`** = `str`
- **`quote`** = `Optional[str]`
- **`source_ref`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`speaker`** = `Optional[SpeakerItem]`
- **`task`** = `Optional[TaskItem]`
- **`same_person`** = `Optional[SamePersonItem]`
- **`spelling`** = `Optional[SpellingItem]`
- **`agent_proposal`** = `Optional[AgentProposalItem]`

### `matching_payload(self)`

`@model_validator(mode='after')`

## class `ReviewItemsResponse(BaseModel)`

- **`items`** = `list[ReviewItem]`
- **`remaining_today`** = `int`

## class `ReviewItemsResponseV2(BaseModel)`

- **`items`** = `list[ReviewItemV2]`
- **`remaining_today`** = `int`

## class `SpeakerAnswer(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`person_id`** = `Optional[str]`
- **`new_person_name`** = `Optional[str]`
- **`is_me`** = `bool`

### `single_identity(self)`

`@model_validator(mode='after')`

## class `TaskAnswer(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`decision`** = `Literal['accept', 'dismiss']`
- **`dismiss_reason`** = `Optional[Literal['already_done', 'not_mine', 'not_useful']]`
- **`edited_description`** = `Optional[str]`
- **`due_at`** = `Optional[AwareDatetime]`
- **`workstream_id`** = `Optional[str]`

## class `SamePersonAnswer(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`decision`** = `Literal['yes', 'no', 'not_sure']`

## class `SpellingAnswer(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`value`** = `str`

## class `AgentProposalAnswer(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`decision`** = `Literal['accept', 'dismiss']`

## class `ReviewAnswer(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`speaker`** = `Optional[SpeakerAnswer]`
- **`task`** = `Optional[TaskAnswer]`
- **`same_person`** = `Optional[SamePersonAnswer]`
- **`spelling`** = `Optional[SpellingAnswer]`
- **`not_sure`** = `bool`

### `single_answer(self)`

`@model_validator(mode='after')`

## class `ReviewAnswerV2(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`speaker`** = `Optional[SpeakerAnswer]`
- **`task`** = `Optional[TaskAnswer]`
- **`same_person`** = `Optional[SamePersonAnswer]`
- **`spelling`** = `Optional[SpellingAnswer]`
- **`agent_proposal`** = `Optional[AgentProposalAnswer]`
- **`not_sure`** = `bool`

### `single_answer(self)`

`@model_validator(mode='after')`

## class `ReviewAnswerReceipt(BaseModel)`

- **`item_id`** = `str`
- **`applied`** = `bool`
- **`remaining_today`** = `int`

## class `ChangeRef(BaseModel)`

- **`type`** = `Literal['person', 'organization', 'project', 'conversation', 'memory', 'task']`
- **`id`** = `str`
- **`label`** = `str`

## class `ReviewChangeDiff(BaseModel)`

Bounded before/after excerpt. Released clients ignore this object.

``group_key`` is stable for the same term change across conversations so a
client can group by change, by conversation, or by term.

- **`target_label`** = `Optional[str]`
- **`field`** = `Optional[str]`
- **`before`** = `Optional[str]`
- **`after`** = `Optional[str]`
- **`context_before`** = `Optional[str]`
- **`context_after`** = `Optional[str]`
- **`occurrences`** = `Optional[int]`
- **`source_title`** = `Optional[str]`
- **`source_started_at`** = `Optional[datetime]`
- **`group_key`** = `Optional[str]`

### `omit_empty(self, handler)`

`@model_serializer(mode='wrap')`

## class `ReviewChange(BaseModel)`

- **`change_id`** = `str`
- **`kind`** = `Literal['rename', 'merge_memories', 'update_person', 'label_speaker', 'title_conversation', 'close_task', 'other']`
- **`title`** = `str`
- **`reason`** = `Optional[str]`
- **`snippet`** = `Optional[str]`
- **`edit_kind`** = `Optional[str]`
- **`before`** = `Optional[str]`
- **`after`** = `Optional[str]`
- **`context`** = `Optional[SpellingContext]`
- **`refs`** = `list[ChangeRef]`
- **`created_at`** = `datetime`
- **`undone`** = `bool`
- **`diff`** = `Optional[ReviewChangeDiff]`

### `omit_empty_diff(self, handler)`

`@model_serializer(mode='wrap')`

## class `ReviewChangesResponse(BaseModel)`

- **`changes`** = `list[ReviewChange]`
- **`next_cursor`** = `Optional[str]`

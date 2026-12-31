# `models.structured_extraction`

<small>`models/structured_extraction.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/structured_extraction.py)</small>

**`GIST_MAX_WORDS`** = `12`

**`SALIENCE_DESCRIPTION`** = `"'highlight' for owner-engaged back-and-forth with another person, whatever the topic, including chores and casual home `


## class `ExtractedActionItem(BaseModel)`

- **`reminder_intent`** = `Optional[ReminderIntent]`
- **`description`** = `str`
- **`due_at`** = `Optional[datetime]`
- **`capture_kind`** = `Optional[Literal['explicit_command', 'clear_commitment', 'direct_request', 'inferred_next_step']]`
- **`capture_confidence`** = `Optional[float]`
- **`ownership_confidence`** = `Optional[float]`
- **`capture_owner`** = `Optional[Literal['user', 'other', 'unknown']]`
- **`owner_name`** = `Optional[str]`
- **`context`** = `Optional[str]`
- **`due_certainty`** = `Optional[Literal['confirmed', 'tentative']]`
- **`concrete_deliverable`** = `Optional[bool]`
- **`candidate_action`** = `Optional[Literal['create', 'update', 'complete']]`
- **`target_task_id`** = `Optional[str]`
- **`source_segment_ids`** = `List[str]`

### `drop_out_of_vocabulary_literals(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

### `to_action_item(self) -> ActionItem`

## class `ActionItemsExtraction(BaseModel)`

- **`action_items`** = `List[ExtractedActionItem]`

### `keep_usable_content(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

### `to_action_items(self) -> List[ActionItem]`

## class `ConversationStructureExtraction(BaseModel)`

- **`title`** = `str`
- **`overview`** = `str`
- **`emoji`** = `str`
- **`category`** = `CategoryEnum`

### `set_category_default_on_error(cls, v: Any) -> CategoryEnum`

`@field_validator('category', mode='before')` `@classmethod`

## class `ExtractedEvent(BaseModel)`

- **`title`** = `str`
- **`description`** = `str`
- **`start`** = `datetime`
- **`duration`** = `int`

### `default_unusable_duration(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

Fall back to the documented default instead of rejecting the event.

A non-positive or unparseable duration still leaves a real event on the calendar; the field
already declares 30 minutes as its answer for "the extractor did not say", which is exactly
what a `0` means here.

### `to_event(self) -> Event`

## class `ExtractedSection(BaseModel)`

- **`output_aliases`** = `ClassVar[dict[str, tuple[str, ...]]]`
- **`heading`** = `str`
- **`body_markdown`** = `str`
- **`source_segment_ids`** = `List[str]`

### `to_section(self) -> Section`

## class `ExtractedRichSection(ExtractedSection)`

- **`kind`** = `Literal['main', 'side_notes']`

### `to_section(self) -> Section`

## class `ExtractedParticipant(BaseModel)`

- **`name`** = `Optional[str]`
- **`email`** = `Optional[str]`
- **`organization`** = `Optional[str]`
- **`role`** = `Optional[str]`
- **`is_ai_agent`** = `bool`
- **`alias`** = `Optional[str]`
- **`speaker_bindings`** = `List[int]`
- **`source`** = `str`

### `keep_numeric_bindings(cls, value)`

`@field_validator('speaker_bindings', mode='before')` `@classmethod`

### `to_participant(self) -> Participant`

## class `ExtractedInsight(BaseModel)`

- **`text`** = `str`
- **`kind`** = `Literal['prior_meeting', 'goal', 'memory', 'person']`

### `to_insight(self) -> Insight`

## class `StructuredExtraction(BaseModel)`

- **`title`** = `str`
- **`overview`** = `str`
- **`gist`** = `str`
- **`emoji`** = `str`
- **`category`** = `CategoryEnum`
- **`sections`** = `List[ExtractedSection]`
- **`action_items`** = `List[ExtractedActionItem]`
- **`events`** = `List[ExtractedEvent]`

### `keep_usable_content(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

### `set_category_default_on_error(cls, v: Any) -> CategoryEnum`

`@field_validator('category', mode='before')` `@classmethod`

### `clip_gist_words(cls, value: Any) -> str`

`@field_validator('gist', mode='before')` `@classmethod`

### `to_structured(self) -> Structured`

## class `RichStructuredExtraction(StructuredExtraction)`

Notes-v2 schema extension parsed only when rich meeting context is on.

The base ``StructuredExtraction`` format instructions are embedded in the
shared static prompt prefix, so the flag-off prompt stays byte-identical
only while this richer schema lives on a subclass the legacy path never
parses.

- **`sections`** = `List[ExtractedRichSection]`
- **`meeting_type`** = `Optional[MeetingType]`
- **`participants`** = `List[ExtractedParticipant]`
- **`salience`** = `Optional[Salience]`
- **`insights`** = `List[ExtractedInsight]`

### `keep_usable_rich_content(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

### `to_structured(self) -> Structured`

## class `AgentNotesParticipant(BaseModel)`

A participant the notes agent identified, with the evidence that names them.

- **`name`** = `str`
- **`speaker`** = `Optional[str]`
- **`organization`** = `Optional[str]`
- **`is_ai_agent`** = `bool`
- **`evidence_kind`** = `Optional[AgentEvidenceKind]`
- **`evidence`** = `str`

### `clip_evidence(cls, value: Any) -> Any`

`@field_validator('evidence', mode='before')` `@classmethod`

### `drop_unknown_kind(cls, value: Any) -> Any`

`@field_validator('evidence_kind', mode='before')` `@classmethod`

### `to_participant(self) -> Participant`

## class `ExtractedOpenLoop(BaseModel)`

One checkable deliverable owed around the owner's work or errands.

``who`` is the person/role as named in the source, or ``unknown`` for a
passive/unattributed request; never an invented name.

- **`who`** = `str`
- **`what`** = `str`
- **`by_when`** = `Optional[str]`
- **`evidence`** = `str`
- **`work_related`** = `Optional[bool]`

### `clip_text(cls, value: Any) -> Any`

`@field_validator('who', 'what', 'evidence', mode='before')` `@classmethod`

## class `ExtractedObservedIssue(BaseModel)`

At most one narrow observed defect or errand blocker per conversation.

- **`kind`** = `Literal['work_defect', 'errand_blocker']`
- **`what`** = `str`
- **`by_when`** = `Optional[str]`
- **`evidence`** = `str`
- **`work_related`** = `Optional[bool]`

### `clip_text(cls, value: Any) -> Any`

`@field_validator('what', 'evidence', mode='before')` `@classmethod`

## class `OpenLoopStructuredExtraction(StructuredExtraction)`

StructuredExtraction plus the OPEN_LOOPS_ENABLED open-loop fields.

The base schema's format instructions are embedded in the shared static
prompt prefix, so the flag-off prompt stays byte-identical only while these
fields live on a subclass the flag-off path never parses — the same rule
RichStructuredExtraction follows.

- **`delegated_by_user`** = `List[ExtractedOpenLoop]`
- **`commitments_by_others`** = `List[ExtractedOpenLoop]`
- **`observed_issue_or_blocker`** = `Optional[ExtractedObservedIssue]`

### `keep_usable_open_loops(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

## class `AgentNotesSubmission(StructuredExtraction)`

The terminal ``submit_notes`` payload: a StructuredExtraction plus evidenced participants.

A subclass, so the one-shot notes parser schema (and its prompt bytes) stays unchanged.

- **`participants`** = `List[AgentNotesParticipant]`
- **`salience`** = `Optional[Salience]`

### `keep_usable_participants(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

### `to_structured(self) -> Structured`

## class `OpenLoopAgentNotesSubmission(AgentNotesSubmission)`

AgentNotesSubmission that also parses the open-loop fields when enabled.

The agentic submit tool does not request these fields yet; they default
empty there. Subclassing keeps the flag-off agent contract unchanged.

- **`delegated_by_user`** = `List[ExtractedOpenLoop]`
- **`commitments_by_others`** = `List[ExtractedOpenLoop]`
- **`observed_issue_or_blocker`** = `Optional[ExtractedObservedIssue]`

### `keep_usable_open_loops(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

## Functions

### `clip_gist(value: Any) -> str`

Collapse whitespace and keep at most ``GIST_MAX_WORDS`` words.

### `scrub_open_loop_fields(data: Any) -> Any`

Drop unusable open-loop values the same way the base schemas drop theirs.

One malformed entry or issue must never cost the note; an out-of-vocabulary
issue kind becomes null rather than failing the extraction. Shared by the
flag-gated subclasses of StructuredExtraction and NotesOutput.

## Internal functions

### `_usable_elements(values: Any, element_model: Type[BaseModel], field: str) -> Any`

### `_keep_usable_content(data: Any, element_models: Dict[str, Type[BaseModel]]) -> Any`

### `_salience(value: Any) -> Optional[str]`

An out-of-vocabulary salience answer is dropped, never the whole note.

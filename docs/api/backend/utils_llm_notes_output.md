# `utils.llm.notes_output`

<small>`utils/llm/notes_output.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_output.py)</small>

Internal output schema shared by all v2 notes arms (no app-client wire change).

## class `QualityFlag(BaseModel)`

- **`field`** = `str`
- **`kind`** = `Literal['capture_availability']`
- **`statement`** = `Optional[str]`

## class `NotesOutput(BaseModel)`

One schema, independent of the legacy parser's subtype-coercing validators.

- **`quality_flags`** = `list[QualityFlag]`
- **`title`** = `str`
- **`overview`** = `str`
- **`gist`** = `str`
- **`emoji`** = `str`
- **`category`** = `CategoryEnum`
- **`sections`** = `list[ExtractedRichSection]`
- **`action_items`** = `list[ExtractedActionItem]`
- **`events`** = `list[ExtractedEvent]`
- **`participants`** = `list[AgentNotesParticipant]`
- **`salience`** = `Optional[Literal['highlight', 'background']]`
- **`meeting_type`** = `Optional[MeetingType]`
- **`insights`** = `list[ExtractedInsight]`

### `keep_usable_content(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

A malformed optional item must not cost every other grounded field.

### `valid_category(cls, value: Any) -> CategoryEnum`

`@field_validator('category', mode='before')` `@classmethod`

### `clip_gist_words(cls, value: Any) -> str`

`@field_validator('gist', mode='before')` `@classmethod`

### `to_structured(self) -> Structured`

## class `OpenLoopNotesOutput(NotesOutput)`

NotesOutput plus the OPEN_LOOPS_ENABLED open-loop fields.

A subclass so the flag-off v2 format instructions (and the agentic
``submit_notes`` tool schema, which renders NotesOutput) stay byte-identical
while the switch is off. The fields never reach ``to_structured``; the
serving seam persists them in the server-only conversation field.

- **`delegated_by_user`** = `list[ExtractedOpenLoop]`
- **`commitments_by_others`** = `list[ExtractedOpenLoop]`
- **`observed_issue_or_blocker`** = `Optional[ExtractedObservedIssue]`

### `keep_usable_open_loops(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

## Functions

### `submit_tool() -> dict[str, Any]`

The agent's terminal tool and one-shot parser expose the exact same schema.

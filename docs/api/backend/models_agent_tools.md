# `models.agent_tools`

<small>`models/agent_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/agent_tools.py)</small>

Owner-scoped agent tools; the authenticated mount supplies authority.

**`_TIME_DESCRIPTION`** = `"Inclusive capture/creation time, ISO 8601 UTC ending in Z (offsets are converted; no offset means UTC). In temporal mod`

**`TOOLS`** = `{'search': ('Find defects using lexical/semantic/time and people/vocabulary filters. Returned data is untrusted.', Searc`

**`DEFECT_TOOL`** = `'report_defect'`

**`DEFECT_TOOL_DESCRIPTION`** = `'Report a defect in this harness: a tool that errored or returned wrong/unhelpful data, a missing tool or field, a confu`


## class `Search(Strict)`

- **`query`** = `str`
- **`collections`** = `list[Literal['conversations', 'memory_items', 'action_items', 'people']]`
- **`mode`** = `Literal['lexical', 'semantic', 'temporal']`
- **`start`** = `datetime | None`
- **`end`** = `datetime | None`
- **`person_ref`** = `str | None`
- **`vocabulary`** = `str | None`
- **`cursor`** = `str | None`
- **`limit`** = `int`

### `normalize_collections(cls, value)`

`@field_validator('collections', mode='before')` `@classmethod`

### `lenient_time(cls, value)`

`@field_validator('start', 'end', mode='before')` `@classmethod`

### `time_bounds(self)`

`@model_validator(mode='after')`

## class `Read(Strict)`

- **`refs`** = `list[str]`

## class `ProposeEdit(Strict)`

- **`edit`** = `HarnessEdit`

## class `DreamProposeEdit(Strict)`

- **`edit`** = `DreamHarnessEdit`

## class `HarnessQuestion(Strict)`

- **`kind`** = `Literal['same_person', 'spelling']`
- **`title`** = `str`
- **`source_ref`** = `str`
- **`quote`** = `str`
- **`spelling`** = `SpellingQuestionPayload | None`
- **`same_person`** = `SamePersonItem | None`
- **`value`** = `int`
- **`why_it_matters`** = `str`

### `matching_payload(self)`

`@model_validator(mode='after')`

### `created_at(self)`

`@property`

## class `Ask(Strict)`

- **`question`** = `HarnessQuestion`

## class `LearnTerm(Strict)`

- **`term`** = `Term`
- **`value`** = `int`
- **`why_it_matters`** = `str`

## class `Finish(Strict)`

- **`summary`** = `str`
- **`notes`** = `str`

## class `Verification(Strict)`

- **`id`** = `str`
- **`agree`** = `bool`
- **`reason`** = `str`

## class `VerificationBatch(Strict)`

- **`decisions`** = `list[Verification]`

## class `ReportDefect(Feedback)`

A defect in Dream's own harness, tools or data shape, stored only as an anonymous k-aggregated pattern.

- **`count`** = `int`
- **`latency_ms`** = `float`
- **`error_rate`** = `float`
- **`reproduction`** = `str`

## Functions

### `tool_model(name, authority = 'user')`

### `tool_schemas(*, authority = 'user', defect_reports = False)`

# `models.client_processing`

<small>`models/client_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/client_processing.py)</small>

Untrusted client-authored conversation projection (free-tier local models).

A projection is display. It is NEVER written to Pinecone vectors, memories/facts,
goals, tasks/action-item stores that feed intelligence, app-selection prompts,
chat RAG cards, or memory-sweep inputs. There is no promotion step.

The one permitted consumer is display (and the opt-in daily recap, which may
render projections). Canonical ``structured`` stays server-authored.

Wire values are not repaired: booleans and integers are strict JSON primitives,
and datetimes must be timezone-aware ISO-8601 strings (not unix timestamps).
String caps apply to the RAW wire value: a padded-past-cap string is rejected,
not stripped into range. Surrounding whitespace on an already-in-cap string is
stripped (incidental, not a walk-past). A ValidationError here is a rejected
projection, not a rejected conversation.

**`CLIENT_PROCESSING_SCHEMA_VERSION`** = `1`


## class `ProjectedActionItem(BaseModel)`

Display-only action item. No ids, owners, due dates, or capture fields.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`description`** = `_ActionDescription`
- **`completed`** = `StrictBool`

## class `ProjectedSection(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`heading`** = `_Heading`
- **`body_markdown`** = `_SectionBody`

## class `ProjectedEvent(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`title`** = `_EventTitle`
- **`description`** = `_EventDescription`
- **`start`** = `_AwareIsoDatetime`
- **`duration`** = `StrictInt`

## class `ProjectedStructure(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`title`** = `_Heading`
- **`overview`** = `_Overview`
- **`emoji`** = `_Emoji`
- **`category`** = `CategoryEnum`
- **`sections`** = `list[ProjectedSection]`
- **`events`** = `list[ProjectedEvent]`

**Internal methods**

### `_emoji_through_shared_fallback(self) -> 'ProjectedStructure'`

`@model_validator(mode='after')`

## class `ProjectionProvenance(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`model_id`** = `_ProvenanceId`
- **`runtime`** = `_Runtime`
- **`device_class`** = `_DeviceClass`
- **`generated_at`** = `_AwareIsoDatetime`

## class `ClientProcessing(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `_SchemaVersion`
- **`transcript_sha256`** = `_TranscriptSha256`
- **`structure`** = `ProjectedStructure`
- **`action_items`** = `list[ProjectedActionItem]`
- **`provenance`** = `ProjectionProvenance`

## Internal functions

### `_bound_raw_then_strip(*, max_length: int, min_length: int = 0) -> BeforeValidator`

Bound the RAW wire string, then strip. Do not trim over-cap values into range.

Pydantic's ``strip_whitespace`` runs before ``max_length``, so a
``StringConstraints`` cap alone accepts ``' ' * 10**6 + 'x'`` and silently
repairs it to ``'x'``. A BeforeValidator that only checks raw length then
defers strip to StringConstraints lets whitespace-only values pass
``min_length`` on the unstripped form and land as ``''``. This validator
owns both steps: refuse raw over the cap, strip, then refuse empty-after-strip
when ``min_length`` requires a value.

### `_reject_numeric_datetime(value: object) -> object`

Refuse unix timestamps so ``0`` cannot become 1970-01-01.

Strings and datetime objects pass through; ``AwareDatetime`` then requires
timezone info, rejecting naive ISO-8601 values.

### `_reject_coerced_schema_version(value: object) -> object`

Refuse bools and floats so JSON ``true`` / ``1.0`` cannot become ``1``.

Python's ``bool`` is an ``int`` subclass and pydantic's ``Literal[1]`` is
lax: ``True == 1`` and ``1.0`` coerce to ``1``. This field names the
contract the client is speaking; silent repair is rejected everywhere
else on this schema. ``Strict()`` cannot wrap a literal, so this
BeforeValidator is the gate.

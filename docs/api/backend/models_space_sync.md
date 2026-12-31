# `models.space_sync`

<small>`models/space_sync.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/space_sync.py)</small>

Wire models for the dark spaces device-sync protocol.

## class `SpaceChangeEntry(BaseModel)`

- **`seq`** = `int`
- **`entity`** = `str`
- **`entity_id`** = `str`
- **`op`** = `Literal['upsert', 'delete']`
- **`rev`** = `int`
- **`actor_uid`** = `str`
- **`client_mutation_id`** = `str | None`
- **`ts`** = `float`

## class `SpaceRow(BaseModel)`

- **`entity`** = `str`
- **`entity_id`** = `str`
- **`author_id`** = `str`
- **`rev`** = `int`
- **`doc`** = `dict[str, Any]`
- **`updated_at`** = `float`

### `wire_document(self, value)`

`@field_serializer('doc', when_used='json')`

## class `SpaceChangesResponse(BaseModel)`

- **`entries`** = `list[SpaceChangeEntry]`
- **`rows`** = `list[SpaceRow]`
- **`next_cursor`** = `int`
- **`head`** = `int`
- **`epoch`** = `int`

## class `SpaceSnapshotResponse(BaseModel)`

- **`rows`** = `list[SpaceRow]`
- **`entries`** = `list[SpaceChangeEntry]`
- **`next_page_token`** = `str | None`
- **`head`** = `int`
- **`epoch`** = `int`

## class `SpaceCursorRequest(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`device_id`** = `str`
- **`last_seq`** = `int`

## class `SpaceCursorResponse(BaseModel)`

- **`status`** = `Literal['ok']`
- **`last_seq`** = `int`
- **`head`** = `int`
- **`epoch`** = `int`

## class `PatchSpaceEntityOperation(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`type`** = `Literal['patch']`
- **`fields`** = `dict[str, Any]`

### `decode_fields(cls, value)`

`@field_validator('fields')` `@classmethod`

### `wire_fields(self, value)`

`@field_serializer('fields', when_used='json')`

## class `DeleteSpaceEntityOperation(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`type`** = `Literal['delete']`

## class `SpaceMutationRequest(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`entity`** = `str`
- **`entity_id`** = `str`
- **`client_mutation_id`** = `str`
- **`base_revision`** = `Union[StrictInt, datetime]`
- **`operation`** = `SpaceMutationOperation`

### `revision_token(cls, value)`

`@field_validator('base_revision', mode='before')` `@classmethod`

### `aware_revision(cls, value)`

`@field_validator('base_revision')` `@classmethod`

### `bounded_operation(cls, value)`

`@field_validator('operation')` `@classmethod`

## class `SpaceMutationResponse(BaseModel)`

- **`status`** = `Literal['ok']`
- **`client_mutation_id`** = `str`
- **`entity`** = `str`
- **`entity_id`** = `str`
- **`rev`** = `int`
- **`seq`** = `int`
- **`replayed`** = `bool`

## class `SpaceMutationConflictResponse(BaseModel)`

- **`status`** = `Literal['conflict']`
- **`code`** = `Literal['base_revision_mismatch', 'mutation_id_reused', 'revision_unavailable']`
- **`client_mutation_id`** = `str`
- **`entity`** = `str`
- **`entity_id`** = `str`
- **`row`** = `SpaceRow | None`

## Internal functions

### `_encode_document_value(value: Any) -> Any`

Use the cell codec's reserved singleton {$bytes: base64} for binary values.

Recurse before Pydantic's JSON conversion, which otherwise assumes UTF-8.
As in the cell codec, a one-key $bytes object is reserved, not a literal map.

### `_decode_document_value(value: Any) -> Any`

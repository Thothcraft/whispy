# `models.memory_imports`

<small>`models/memory_imports.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_imports.py)</small>

## class `MemoryImportRunStatus(str, Enum)`

- **`received`** = `'received'`
- **`extracting`** = `'extracting'`
- **`completed`** = `'completed'`
- **`failed`** = `'failed'`
- **`cancelled`** = `'cancelled'`

## class `MemoryImportArtifactSourceState(str, Enum)`

- **`active`** = `'active'`
- **`tombstoned`** = `'tombstoned'`
- **`purged`** = `'purged'`

## class `MemoryImportBatchItem(BaseModel)`

- **`external_id`** = `Optional[str]`
- **`occurred_at`** = `Optional[datetime]`
- **`title`** = `Optional[str]`
- **`snippet`** = `Optional[str]`
- **`content`** = `Optional[str]`
- **`content_hash`** = `Optional[str]`
- **`metadata`** = `Dict[str, Any]`
- **`client_device_id`** = `Optional[str]`

### `normalize_optional_string(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('external_id', 'title', 'snippet', 'content', 'content_hash', 'client_device_id')` `@classmethod`

### `require_identity_or_content(self)`

`@model_validator(mode='after')`

## class `MemoryImportBatchRequest(BaseModel)`

- **`source_type`** = `str`
- **`import_run_id`** = `Optional[str]`
- **`source_account_hash`** = `Optional[str]`
- **`importer_version`** = `str`
- **`extractor_version`** = `Optional[str]`
- **`items`** = `List[MemoryImportBatchItem]`

### `normalize_source_string(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('source_type', 'import_run_id', 'source_account_hash', 'importer_version', 'extractor_version')` `@classmethod`

### `require_source_type(self)`

`@model_validator(mode='after')`

## class `MemoryImportBatchResponse(BaseModel)`

- **`run_id`** = `str`
- **`artifacts_received`** = `int`
- **`artifacts_created`** = `int`
- **`artifacts_deduped`** = `int`
- **`candidates_created`** = `int`
- **`status`** = `MemoryImportRunStatus`

## class `MemoryImportRun(BaseModel)`

- **`run_id`** = `str`
- **`uid`** = `str`
- **`source_type`** = `str`
- **`source_account_hash`** = `Optional[str]`
- **`importer_version`** = `str`
- **`extractor_version`** = `Optional[str]`
- **`status`** = `MemoryImportRunStatus`
- **`artifact_count`** = `int`
- **`candidate_count`** = `int`
- **`accepted_count`** = `int`
- **`promoted_count`** = `int`
- **`deduped_count`** = `int`
- **`started_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`completed_at`** = `Optional[datetime]`
- **`last_error`** = `Optional[str]`

## class `MemoryImportArtifact(BaseModel)`

- **`artifact_id`** = `str`
- **`uid`** = `str`
- **`run_id`** = `str`
- **`source_type`** = `str`
- **`external_id`** = `Optional[str]`
- **`content_hash`** = `str`
- **`title`** = `Optional[str]`
- **`snippet`** = `Optional[str]`
- **`redacted_body`** = `Optional[str]`
- **`metadata`** = `Dict[str, Any]`
- **`occurred_at`** = `Optional[datetime]`
- **`captured_at`** = `datetime`
- **`client_device_id`** = `Optional[str]`
- **`source_state`** = `MemoryImportArtifactSourceState`
- **`redaction_status`** = `str`
- **`sensitivity_labels`** = `List[str]`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`

### `normalize_sensitivity_labels(cls, value: List[str]) -> List[str]`

`@field_validator('sensitivity_labels')` `@classmethod`

## Functions

### `utc_now() -> datetime`

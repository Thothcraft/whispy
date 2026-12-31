# `models.memory_evidence`

<small>`models/memory_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_evidence.py)</small>

**`EVIDENCE_IDENTITY_FIELDS`** = `frozenset({'evidence_id', 'source_type', 'source_id', 'source_version', 'conversation_id', 'artifact_refs', 'quote_refs'`

**`EVIDENCE_METADATA_FIELDS`** = `frozenset({'captured_at', 'source_signal', 'extractor_id', 'extractor_version', 'capture_confidence', 'independence_grou`

**`EVIDENCE_STATE_FIELDS`** = `frozenset({'artifact_preservation', 'source_state', 'source_state_reason', 'provenance_visibility', 'redaction_status', `


## class `SourceState(str, Enum)`

- **`active`** = `'active'`
- **`missing`** = `'missing'`
- **`tombstoned`** = `'tombstoned'`
- **`purged`** = `'purged'`

## class `SourceStateReason(str, Enum)`

- **`ephemeral_already_missing`** = `'ephemeral_already_missing'`
- **`dropped_before_copy`** = `'dropped_before_copy'`
- **`deleted_by_user`** = `'deleted_by_user'`
- **`account_purged`** = `'account_purged'`
- **`copy_failed`** = `'copy_failed'`
- **`explicit_loss`** = `'explicit_loss'`
- **`not_applicable`** = `'not_applicable'`

## class `ArtifactPreservationState(str, Enum)`

- **`preserved`** = `'preserved'`
- **`ephemeral_already_missing`** = `'ephemeral_already_missing'`
- **`dropped_before_copy`** = `'dropped_before_copy'`
- **`deleted_by_user`** = `'deleted_by_user'`
- **`account_purged`** = `'account_purged'`
- **`copy_failed`** = `'copy_failed'`
- **`explicit_loss`** = `'explicit_loss'`
- **`not_applicable`** = `'not_applicable'`

## class `ProvenanceVisibility(str, Enum)`

- **`visible`** = `'visible'`
- **`redacted`** = `'redacted'`
- **`hidden`** = `'hidden'`

## class `RedactionStatus(str, Enum)`

- **`active`** = `'active'`
- **`redacted`** = `'redacted'`
- **`tombstoned`** = `'tombstoned'`
- **`purged`** = `'purged'`

## class `ArtifactRef(BaseModel)`

- **`artifact_id`** = `Optional[str]`
- **`uri`** = `Optional[str]`
- **`checksum`** = `Optional[str]`
- **`size_bytes`** = `Optional[int]`
- **`preservation`** = `ArtifactPreservationState`

### `validate_optional_nonblank(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('artifact_id', 'uri', 'checksum')` `@classmethod`

## class `MemoryEvidence(BaseModel)`

- **`evidence_id`** = `str`
- **`source_type`** = `str`
- **`source_id`** = `Optional[str]`
- **`source_version`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`
- **`artifact_refs`** = `List[ArtifactRef]`
- **`artifact_preservation`** = `ArtifactPreservationState`
- **`quote_refs`** = `List[Dict[str, Any]]`
- **`content_hash`** = `Optional[str]`
- **`lineage_id`** = `Optional[str]`
- **`source_state`** = `SourceState`
- **`source_state_reason`** = `Optional[SourceStateReason]`
- **`provenance_visibility`** = `ProvenanceVisibility`
- **`redaction_status`** = `RedactionStatus`
- **`encryption_or_redaction_status`** = `RedactionStatus`
- **`patch_id`** = `Optional[str]`
- **`commit_id`** = `Optional[str]`
- **`client_device_id`** = `Optional[str]`
- **`captured_at`** = `Optional[AwareDatetime]`
- **`source_signal`** = `Optional[str]`
- **`extractor_id`** = `Optional[str]`
- **`extractor_version`** = `Optional[str]`
- **`capture_confidence`** = `Optional[float]`
- **`independence_group`** = `Optional[str]`
- **`attribution`** = `Optional[str]`

### `validate_required_nonblank(cls, value: str) -> str`

`@field_validator('evidence_id', 'source_type')` `@classmethod`

### `validate_optional_nonblank(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('source_id', 'source_version', 'conversation_id', 'content_hash', 'lineage_id')` `@classmethod`

### `validate_client_device_id(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('client_device_id')` `@classmethod`

### `validate_source_identity(self)`

`@model_validator(mode='after')`

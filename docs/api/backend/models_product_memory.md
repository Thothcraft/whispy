# `models.product_memory`

<small>`models/product_memory.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/product_memory.py)</small>

**`DEFAULT_SHORT_TERM_TTL`** = `timedelta(hours=48)`

**`DEFAULT_SHORT_TERM_TTL_DAYS`** = `2`

**`RESTRICTED_SENSITIVITY_LABELS`** = `frozenset({'credential', 'secret', 'financial', 'health', 'intimate', 'minor', 'minors', 'workplace_confidential', 'iden`

**`MAX_LEDGER_CONTENT_CHARACTERS`** = `4000`

**`MAX_LEDGER_PLAYBOOK_BODY_CHARACTERS`** = `24000`

**`MAX_LEDGER_SLOT_CHARACTERS`** = `64`

**`MAX_LEDGER_TRIGGER_CONDITION_KEYS`** = `13`

**`MAX_LEDGER_TRIGGER_CONDITION_CHARACTERS`** = `8000`

**`MAX_MEMORY_ARGUMENTS_JSON_BYTES`** = `8 * 1024`


## class `MemoryLayer(str, Enum)`

- **`short_term`** = `'short_term'`
- **`long_term`** = `'long_term'`
- **`archive`** = `'archive'`

## class `MemoryKind(str, Enum)`

Semantic kind for the intent-backed knowledge ledger.

``tier`` remains a storage-compatibility projection during the client
migration. It is not the lifecycle authority for ledger rows.

- **`fact`** = `'fact'`
- **`document`** = `'document'`
- **`trigger`** = `'trigger'`

## class `MemorySubjectScope(str, Enum)`

- **`primary_user`** = `'primary_user'`
- **`user_owned_project`** = `'user_owned_project'`
- **`user_relationship`** = `'user_relationship'`
- **`third_party`** = `'third_party'`

## class `LedgerWriteReason(str, Enum)`

- **`direct_user_statement`** = `'direct_user_statement'`
- **`explicit_remember`** = `'explicit_remember'`
- **`agent_reusable_conclusion`** = `'agent_reusable_conclusion'`
- **`recurring_workflow`** = `'recurring_workflow'`
- **`standing_trigger`** = `'standing_trigger'`
- **`onboarding`** = `'onboarding'`
- **`daily_reconciliation`** = `'daily_reconciliation'`
- **`legacy_migration`** = `'legacy_migration'`

## class `MemoryItemStatus(str, Enum)`

- **`active`** = `'active'`
- **`superseded`** = `'superseded'`
- **`hidden`** = `'hidden'`
- **`tombstoned`** = `'tombstoned'`

## class `ProcessingState(str, Enum)`

- **`pending`** = `'pending'`
- **`processed`** = `'processed'`
- **`blocked`** = `'blocked'`

## class `MemoryConsumer(str, Enum)`

- **`omi_chat`** = `'omi_chat'`
- **`agent`** = `'agent'`
- **`third_party`** = `'third_party'`
- **`developer_api`** = `'developer_api'`
- **`mcp`** = `'mcp'`
- **`admin_debug`** = `'admin_debug'`
- **`eval`** = `'eval'`
- **`unknown`** = `'unknown'`

## class `AccessDecision`

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`reason`** = `str`

## class `MemoryAccessPolicy`

Decorators: `dataclass(frozen=True)`

- **`consumer`** = `MemoryConsumer`
- **`app_has_default_memory_grant`** = `bool`
- **`archive_capability`** = `bool`
- **`raw_provenance_capability`** = `bool`

### `for_omi_chat(cls, archive_capability: bool = False) -> 'MemoryAccessPolicy'`

`@classmethod`

### `for_third_party(cls, app_has_default_memory_grant: bool = False, archive_capability: bool = False) -> 'MemoryAccessPolicy'`

`@classmethod`

## class `MemoryItemAlias(BaseModel)`

- **`old_memory_id`** = `str`
- **`canonical_memory_id`** = `str`
- **`uid`** = `str`
- **`reason`** = `str`
- **`created_at`** = `datetime`

### `validate_alias(self)`

`@model_validator(mode='after')`

## class `MemoryItem(BaseModel)`

- **`model_config`** = `ConfigDict(validate_assignment=True)`
- **`memory_id`** = `str`
- **`uid`** = `str`
- **`canonical_memory_id`** = `Optional[str]`
- **`version`** = `int`
- **`tier`** = `MemoryLayer`
- **`status`** = `MemoryItemStatus`
- **`processing_state`** = `ProcessingState`
- **`content`** = `Optional[str]`
- **`normalized_content_key`** = `Optional[str]`
- **`evidence`** = `List[MemoryEvidence]`
- **`source_state`** = `SourceState`
- **`sensitivity_labels`** = `List[str]`
- **`visibility`** = `str`
- **`user_asserted`** = `bool`
- **`captured_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`expires_at`** = `Optional[datetime]`
- **`ledger_commit_id`** = `Optional[str]`
- **`ledger_sequence`** = `Optional[int]`
- **`item_revision`** = `int`
- **`source_commit_id`** = `Optional[str]`
- **`source_commit_sequence`** = `Optional[int]`
- **`content_hash`** = `Optional[str]`
- **`account_generation`** = `int`
- **`promotion`** = `Optional[Dict[str, Any]]`
- **`capture_device_ids`** = `List[str]`
- **`primary_capture_device`** = `Optional[str]`
- **`corroboration_count`** = `int`
- **`last_corroborated_at`** = `Optional[datetime]`
- **`confidence`** = `Optional[float]`
- **`superseded_by`** = `Optional[str]`
- **`subject_entity_id`** = `Optional[str]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`kg_extracted`** = `bool`
- **`graph_ready`** = `bool`
- **`graph_assertion_id`** = `Optional[str]`
- **`graph_plan_hash`** = `Optional[str]`
- **`ledger_schema_version`** = `Optional[str]`
- **`kind`** = `MemoryKind`
- **`subject_scope`** = `MemorySubjectScope`
- **`slot`** = `Optional[str]`
- **`body`** = `Optional[str]`
- **`valid_from`** = `Optional[datetime]`
- **`valid_to`** = `Optional[datetime]`
- **`curation_weight`** = `int`
- **`trigger_condition`** = `Dict[str, Any]`
- **`intent_backed`** = `bool`
- **`write_reason`** = `Optional[LedgerWriteReason]`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('memory_id', 'uid', 'visibility')` `@classmethod`

### `validate_version(cls, value: int) -> int`

`@field_validator('version')` `@classmethod`

### `validate_timezone(cls, value: Optional[datetime]) -> Optional[datetime]`

`@field_validator('captured_at', 'updated_at', 'expires_at', 'valid_from', 'valid_to')` `@classmethod`

### `normalize_sensitivity(cls, value: List[str]) -> List[str]`

`@field_validator('sensitivity_labels')` `@classmethod`

### `normalize_slot(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('slot')` `@classmethod`

### `validate_curation_weight(cls, value: int) -> int`

`@field_validator('curation_weight')` `@classmethod`

### `validate_trigger_condition_size(cls, value: Dict[str, Any]) -> Dict[str, Any]`

`@field_validator('trigger_condition')` `@classmethod`

### `source_ids(self) -> List[str]`

`@computed_field(return_type=List[str])` `@property`

Exact query projection of the current embedded evidence identities.

### `validate_tier_invariants(self)`

`@model_validator(mode='after')`

## Functions

### `undecided_visible() -> bool`

Keep owed decisions visible; explicit false is the operational rollback.

### `awaiting_memory_decision(item: 'MemoryItem') -> bool`

### `visible_memory_tier(item: 'MemoryItem') -> 'MemoryLayer'`

Project historical Review archives without rewriting their audit trail.

### `normalized_memory_content_key(content: Optional[str]) -> Optional[str]`

Stable casefolded content identity used by authority-safe dedupe.

### `memory_item_has_lifecycle_metadata(item: MemoryItem) -> bool`

Return whether a row still carries legacy lifecycle audit metadata.

### `new_memory_id() -> str`

### `default_short_term_expiry(captured_at: datetime) -> datetime`

### `effective_short_term_expiry(item: MemoryItem) -> datetime`

Return the sooner of stored expiry and the current 48-hour policy.

Already-written Short-term rows may still carry a 30-day ``expires_at``.
Reads, promotion, and TTL decisions use this so those rows cannot linger
past the live policy window.

### `is_default_access_eligible(item: MemoryItem, policy: MemoryAccessPolicy, now: Optional[datetime] = None) -> AccessDecision`

### `is_archive_access_eligible(item: MemoryItem, policy: MemoryAccessPolicy, now: Optional[datetime] = None) -> AccessDecision`

### `derived_default_access_allowed(item: MemoryItem, consumer: str) -> bool`

## Internal functions

### `_coerce_aware_utc(value: datetime) -> datetime`

### `_base_policy_checks(item: MemoryItem, policy: MemoryAccessPolicy, now: datetime) -> Optional[AccessDecision]`

### `_has_restricted_sensitivity(item: MemoryItem) -> bool`

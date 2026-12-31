# `utils.memory.knowledge_ledger`

<small>`utils/memory/knowledge_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/knowledge_ledger.py)</small>

Intent-backed knowledge ledger on the canonical MemoryService authority.

This module deliberately owns no database collection. It builds semantic
ledger operations and delegates durability, idempotency, evidence, outbox,
privacy, and deletion behavior to the existing canonical apply transaction.

**`DEFAULT_PROFILE_CHARACTER_BUDGET`** = `PROFILE_CHARACTER_BUDGET`

**`MAX_PLAYBOOK_BODY_CHARACTERS`** = `MAX_LEDGER_PLAYBOOK_BODY_CHARACTERS`

**`MAX_TRIGGER_CONDITION_KEYS`** = `MAX_LEDGER_TRIGGER_CONDITION_KEYS`

**`_DIRECT_USER_AMEND_AUTHORITY`** = `object()`


## class `LedgerProvenance(BaseModel)`

Minimum auditable source identity for a ledger write.

- **`source_id`** = `str`
- **`source_type`** = `str`
- **`source_version`** = `str`
- **`action_id`** = `str`
- **`artifact_ref`** = `Dict[str, Any]`
- **`quote_refs`** = `List[Dict[str, Any]]`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('source_id', 'source_type', 'source_version', 'action_id')` `@classmethod`

### `validate_serialized_provenance(self)`

`@model_validator(mode='after')`

## class `LedgerWrite(BaseModel)`

- **`kind`** = `MemoryKind`
- **`content`** = `str`
- **`provenance`** = `LedgerProvenance`
- **`write_reason`** = `LedgerWriteReason`
- **`subject_scope`** = `MemorySubjectScope`
- **`subject_entity_id`** = `Optional[str]`
- **`slot`** = `Optional[str]`
- **`body`** = `Optional[str]`
- **`trigger_condition`** = `Dict[str, Any]`
- **`curation_weight`** = `int`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`sensitivity_labels`** = `List[str]`
- **`valid_from`** = `Optional[datetime]`
- **`user_asserted`** = `bool`
- **`visibility`** = `Literal['private', 'public', 'shared']`
- **`supersedes`** = `List[str]`
- **`preserved_evidence`** = `List[MemoryEvidence]`

### `validate_content(cls, value: str) -> str`

`@field_validator('content')` `@classmethod`

### `validate_semantics(self)`

`@model_validator(mode='after')`

## Functions

### `evidence_id_for_ledger_provenance(uid: str, provenance: LedgerProvenance) -> str`

Return the stable evidence identity used by one ledger write.

Retry-aware product mutations use this to recognize their own already
committed append without relying on content equality or mutable lineage
position.

### `save_ledger_write(uid: str, write: LedgerWrite, *, db_client: Any = None, required_source_item: Optional[MemoryItem] = None, ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt] = None, _direct_user_authority: object | None = None) -> str`

Commit one idempotent semantic row through canonical apply.

### `save_fact(uid: str, content: str, *, provenance: LedgerProvenance, write_reason: LedgerWriteReason, slot: Optional[str] = None, subject_scope: MemorySubjectScope = MemorySubjectScope.primary_user, subject_entity_id: Optional[str] = None, curation_weight: int = 0, predicate: Optional[str] = None, arguments: Optional[Dict[str, Any]] = None, valid_from: Optional[datetime] = None, visibility: Literal['private', 'public', 'shared'] = 'private', user_asserted: bool = False, db_client: Any = None, _direct_user_authority: object | None = None) -> str`

### `amend_fact(uid: str, prior_memory_id: str, content: str, *, provenance: LedgerProvenance, write_reason: LedgerWriteReason, slot: Optional[str] = None, subject_scope: MemorySubjectScope = MemorySubjectScope.primary_user, subject_entity_id: Optional[str] = None, curation_weight: int = 0, valid_from: Optional[datetime] = None, visibility: Literal['private', 'public', 'shared'] = 'private', user_asserted: bool = False, db_client: Any = None, required_source_item: Optional[MemoryItem] = None) -> str`

Append a replacement and close the prior row in one canonical commit.

### `reopen_standalone_fact(uid: str, source: MemoryItem, *, operation_id: str, provenance: LedgerProvenance, db_client: Any = None) -> str`

Append one current tail from a standalone closed fact.

The source is fenced by the canonical Firestore apply transaction.  A
source-keyed receipt makes a second client operation fail closed even when
it races the first append; the operation journal makes the same request
UUID an exact retry no-op.

### `amend_user_fact(uid: str, prior_memory_id: str, content: str, *, provenance: LedgerProvenance, write_reason: LedgerWriteReason, slot: Optional[str] = None, subject_scope: MemorySubjectScope = MemorySubjectScope.primary_user, subject_entity_id: Optional[str] = None, curation_weight: int = 0, visibility: Literal['private', 'public', 'shared'] = 'private', db_client: Any = None, required_source_item: Optional[MemoryItem] = None) -> str`

Append a fact only through the explicit user correction/revert path.

### `close_fact(uid: str, memory_id: str, *, valid_to: Optional[datetime] = None, db_client: Any = None) -> MemoryItem`

### `render_profile(items: Iterable[MemoryItem], *, character_budget: int = DEFAULT_PROFILE_CHARACTER_BUDGET) -> str`

Render a deterministic, bounded profile from current user facts only.

## Internal functions

### `_is_review_visible(item: MemoryItem) -> bool`

Reuse the canonical compatibility projection for tri-state review.

### `_row_id(uid: str, write: LedgerWrite) -> str`

### `_evidence_id(uid: str, provenance: LedgerProvenance) -> str`

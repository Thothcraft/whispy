# `utils.memory.knowledge_ledger_writer_transition`

<small>`utils/memory/knowledge_ledger_writer_transition.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/knowledge_ledger_writer_transition.py)</small>

Per-user compatibility/knowledge-ledger writer transition authority.

Only the memory control document and a content-free proof receipt are mutated
here.  In particular, transition completion never rewrites or deletes memory
rows.  Account deletion and privacy enforcement are independent authorities;
callers must not route those operations through ``require_writer_admitted``.

**`_SHA256_RE`** = `re.compile('^[0-9a-f]{64}$')`


## class `WriterTransitionConflictCode(str, Enum)`

- **`missing_control`** = `'missing_control'`
- **`malformed_control`** = `'malformed_control'`
- **`stale_fence`** = `'stale_fence'`
- **`cross_owner`** = `'cross_owner'`
- **`illegal_transition`** = `'illegal_transition'`
- **`invalid_proof`** = `'invalid_proof'`

## class `WriterTransitionError(RuntimeError)`

Base error for writer admission and transition failures.

## class `WriterTransitionConflict(WriterTransitionError)`

A transition request no longer owns the exact control-state fence.

### `__init__(self, code: WriterTransitionConflictCode, message: str)`

## class `MemoryWriterFence(BaseModel)`

The complete compare-and-swap fence for writer-mode transitions.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`uid`** = `str`
- **`head_commit_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`commit_sequence`** = `int`
- **`writer_mode`** = `WriterMode`
- **`writer_epoch`** = `int`
- **`writer_transition_owner`** = `str | None`

### `from_control(cls, control: MemoryControlState) -> 'MemoryWriterFence'`

`@classmethod`

## class `CompleteUnionProofReceipt(BaseModel)`

Content-free proof joined atomically to transition completion.

``extra='forbid'`` is intentional: a caller cannot smuggle memory content,
row bodies, or an unbounded result set into this control-plane receipt.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `Literal['knowledge_ledger_writer_transition.v1']`
- **`status`** = `Literal['complete']`
- **`uid`** = `str`
- **`transition_owner`** = `str`
- **`writer_mode`** = `WriterMode`
- **`target_mode`** = `WriterMode`
- **`writer_epoch`** = `int`
- **`head_commit_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`commit_sequence`** = `int`
- **`complete_union_digest`** = `str`
- **`complete_union_count`** = `int`
- **`generated_at`** = `datetime`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('uid', 'transition_owner', 'head_commit_id')` `@classmethod`

### `validate_complete_union_digest(cls, value: str) -> str`

`@field_validator('complete_union_digest')` `@classmethod`

### `validate_writer_epoch_is_an_integer(cls, value: Any) -> Any`

`@field_validator('writer_epoch', mode='before')` `@classmethod`

### `validate_generated_at(cls, value: datetime) -> datetime`

`@field_validator('generated_at')` `@classmethod`

### `validate_modes(self) -> 'CompleteUnionProofReceipt'`

`@model_validator(mode='after')`

## Functions

### `begin_writer_transition(uid: str, *, target_mode: WriterMode | MemoryWriterClass, transition_owner: str, expected_control: MemoryControlState, db_client: Any | None = None) -> MemoryControlState`

CAS a stable mode into its transition mode and advance both fences.

### `complete_writer_transition(uid: str, *, transition_owner: str, expected_control: MemoryControlState, receipt: CompleteUnionProofReceipt | Mapping[str, Any], db_client: Any | None = None) -> MemoryControlState`

Complete an exact transition fence after an atomic content-free proof.

### `abort_writer_transition(uid: str, *, transition_owner: str, expected_control: MemoryControlState, db_client: Any | None = None) -> MemoryControlState`

Return an exact transition fence to its prior stable writer mode.

## Internal functions

### `_begin_writer_transition_transaction(transaction: Any, db_client: Any, uid: str, target_mode: WriterMode, transition_owner: str, expected_fence: MemoryWriterFence) -> MemoryControlState`

### `_complete_writer_transition_transaction(transaction: Any, db_client: Any, uid: str, transition_owner: str, expected_fence: MemoryWriterFence, receipt: CompleteUnionProofReceipt) -> MemoryControlState`

### `_abort_writer_transition_transaction(transaction: Any, db_client: Any, uid: str, transition_owner: str, expected_fence: MemoryWriterFence) -> MemoryControlState`

### `_execute_transaction(function: Any, db_client: Any, *args: Any) -> Any`

Bind the Firestore decorator at call time so strict local fakes share production semantics.

### `_client_or_default(db_client: Any | None) -> Any`

### `_document(db_client: Any, path: str) -> Any`

### `_receipt_path(uid: str) -> str`

### `_read_control(ref: Any, *, transaction: Any, uid: str) -> MemoryControlState`

### `_parse_persisted_receipt(snapshot: Any) -> CompleteUnionProofReceipt`

### `_required_owner(value: str) -> str`

### `_stable_mode(value: WriterMode | MemoryWriterClass) -> WriterMode`

### `_transition_mode_for(target_mode: WriterMode) -> WriterMode`

### `_prior_stable_mode(transition_mode: WriterMode) -> WriterMode`

### `_require_expected_owner(uid: str, control: MemoryControlState) -> None`

### `_require_transition_expected(control: MemoryControlState, transition_owner: str) -> None`

### `_validated_control_update(control: MemoryControlState, **updates: Any) -> MemoryControlState`

### `_same_nonmode_fence(current: MemoryWriterFence, expected: MemoryWriterFence) -> bool`

### `_is_begin_replay(current: MemoryControlState, expected: MemoryWriterFence, transition_mode: WriterMode, transition_owner: str) -> bool`

### `_is_completed_replay(current: MemoryControlState, expected: MemoryWriterFence, target_mode: WriterMode) -> bool`

### `_is_aborted_replay(current: MemoryControlState, expected: MemoryWriterFence, prior_mode: WriterMode) -> bool`

### `_validate_receipt_fence(receipt: CompleteUnionProofReceipt, expected: MemoryWriterFence, transition_owner: str) -> None`

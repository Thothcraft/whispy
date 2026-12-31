# `database.review_changes`

<small>`database/review_changes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_changes.py)</small>

Atomic reversible edits and journal, with durable agent suppression.

The writer applies the edit and journal in the same ledger transaction. Callers
must never edit first and record later. Undo/redo compare only owned fields,
so unrelated edits survive and conflicting later edits return 409. No deletes
of memories or person records. Entity merges retain a redirect node.

**`WINDOW`** = `timedelta(days=30)`

**`ALLOWED_FIELDS`** = `journal_fields()`

**`_DIFF_CONTEXT`** = `120`

**`_DIFF_SPAN`** = `240`

**`_DIFF_TEXT`** = `500`

**`_DIFF_LABEL`** = `180`

**`_TEXT_FIELDS`** = `('structured.title', 'user_title', 'description', 'name', 'summary', 'language', 'content')`


## class `_Unchanged(Exception)` *(internal)*

## class `AgentEdit(BaseModel)`

Internal writer input. Patch keys are constrained to supported reversible fields.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`collection`** = `Literal['knowledge_nodes', 'people', 'conversations', 'action_items', 'entity_pages', 'dream_vocabulary']`
- **`document_id`** = `str`
- **`patch`** = `dict`

## Functions

### `agent_change_allowed(uid: str, edit_key: str) -> bool`

Dream MUST check this key before planning an edit; record also enforces it.

### `suppress_agent_change(uid: str, edit_key: str) -> None`

A dismissed Review operation uses the same durable fence as an undo.

### `record_agent_change(uid: str, change: ReviewChange, edits: list[AgentEdit] | None = None, *, edit_key: str, memory_edit = None, expected_documents: dict | None = None, expected_records: dict | None = None, entity_merge: tuple[str, str] | None = None, exact_undo: bool = False, witness_records: dict | None = None) -> ReviewChange`

Apply and journal a supported edit exactly once, keyed by change_id.

edit_key is a stable semantic operation key, independent of a run/change id.
Agent retries and new runs cannot bypass an undo with a new change_id.
Speaker transcript/assignment patches must be produced by the authorized
speaker teaching path, including its generation fence; wire clients cannot
supply AgentEdit. Transcript payloads must already be storage-encoded.

### `merge_review_entities(uid: str, change: ReviewChange, left: str, right: str, *, edit_key: str, expected_records: dict | None = None) -> ReviewChange`

Use the existing merge mutation, keeping the secondary as a redirect for facts/edges.

People ids remain stable; the derived page folds facts/edges of both nodes.
Undo restores each node's owned fields through a ledger split mutation.

### `set_undone(uid: str, change_id: str, undone: bool, *, now: datetime | None = None) -> ReviewChange`

### `list_changes(uid: str, cursor: str | None = None, *, now: datetime | None = None) -> ReviewChangesResponse`

### `extract_change_diff(row: object) -> ReviewChangeDiff | None`

Read-time excerpt from an already decrypted, owner-scoped journal row.

Old rows that do not store the before/after text return no diff. This does
not read another document and never returns a whole transcript.

## Internal functions

### `_wire(data: dict) -> ReviewChange`

### `_extract_change_diff(row: object) -> ReviewChangeDiff | None`

### `_is_merge(row: dict, change: dict) -> bool`

### `_as_dict(value: object) -> dict[str, Any]`

### `_as_list(value: object) -> list[Any]`

### `_spelling_or_transcript(row: dict, change: dict) -> ReviewChangeDiff | None`

### `_transcript_diff(rows: list[dict], change: dict) -> ReviewChangeDiff | None`

### `_spelling_terms(change: dict, corrections: list[dict])`

### `_memory_diff(row: dict, change: dict) -> ReviewChangeDiff | None`

### `_memory_text(value, prefer_new: bool = False)`

### `_edit_diff(row: dict, change: dict) -> ReviewChangeDiff | None`

### `_change_text_diff(change: dict) -> ReviewChangeDiff | None`

### `_merge_diff(row: dict, change: dict) -> ReviewChangeDiff | None`

### `_text_field_diff(field: str, before: str, after: str, change: dict) -> ReviewChangeDiff | None`

### `_finish(change: dict, **payload) -> ReviewChangeDiff | None`

### `_changed_spans(before: str, after: str)`

One linear edit span. Sequence matching is quadratic and splits tokens.

### `_window(text: str, start: int, end: int)`

### `_context_texts(change: dict) -> list[str]`

### `_main_text(change: dict, texts: list[str], term: str)`

### `_term_pattern(term: str)`

### `_count_term(text: str, term: str) -> int`

### `_locate(text: str, term: str)`

### `_state_text(state)`

### `_ref_labels(change: dict) -> list[str]`

### `_content_labels(value) -> list[str]`

### `_target_label(change: dict) -> str`

### `_source_title(change: dict) -> str`

### `_source_started(change: dict)`

### `_group_key(field: str, before: str, after: str) -> str`

### `_clip(value: object, limit: int) -> str`

### `_flat(value: object, limit: int) -> str`

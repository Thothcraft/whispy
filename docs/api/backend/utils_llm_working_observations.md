# `utils.llm.working_observations`

<small>`utils/llm/working_observations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/working_observations.py)</small>

**`CLIENT_IMPORT_ERROR`** = `_client_import_error`

**`_CLIENT_IMPORT_ERROR`** = `CLIENT_IMPORT_ERROR`

**`MAX_WORKING_OBSERVATION_ITEMS`** = `32`

**`MEMORY_L1_CACHE_NAMESPACE`** = `'omi-memory-l1-v1'`

**`DECISION_STATES`** = `frozenset({'proposed', 'accepted', 'resolved'})`

**`_ARGUMENT_KEY_LIMIT`** = `64`

**`_ARGUMENT_STRING_LIMIT`** = `1024`

**`_ARGUMENT_CONTAINER_LIMIT`** = `32`

**`_ARGUMENT_DEPTH_LIMIT`** = `4`

**`_TASK_CONTROL_ARGUMENT_KEYS`** = `frozenset({'action_item', 'create_action_item', 'create_task', 'task', 'task_id', 'task_completed', 'task_status', 'comp`


## class `LlmInvoker(Protocol)`

### `invoke(self, messages: Sequence[Any]) -> object`

## class `WorkingObservationBatch(BaseModel)`

- **`items`** = `List[WorkingObservationArchiveItem]`

## class `_L1PromptItem(WorkingObservationArchiveItem)` *(internal)*

- **`archive_id`** = `SkipJsonSchema[str]`
- **`allowed_use`** = `SkipJsonSchema[Optional[str]]`
- **`normal_search_allowed`** = `SkipJsonSchema[bool]`
- **`is_stable_profile_fact`** = `SkipJsonSchema[bool]`
- **`search_result_label`** = `SkipJsonSchema[str]`

## class `_L1PromptBatch(BaseModel)` *(internal)*

- **`items`** = `List[_L1PromptItem]`

## Functions

### `normalize_scoped_claim_arguments(value: Any, *, basis: Optional[str] = None) -> dict[str, Any]`

Normalize existing proposition arguments without creating new slots.

``decision`` is optional.  When present it is one of the three released
states, and ``rationale`` survives only alongside a valid decision.  Task
control fields are intentionally dropped: memory synthesis may describe a
decision, but it never creates or completes a second task.

### `extract_l1_memory_archive_items_from_text(*, uid: str, source_id: str, source_type: str, text: str, user_name: Optional[str] = None, language_instruction: str = '', run_id: Optional[str] = None, persist_route_outcomes: bool = True, db_client: Any = None, llm: LlmInvoker | None = None, strict: bool = False, prompt_prefix: Optional['ConversationPromptPrefix'] = None, prompt_cache_enabled: bool = False, rejected_memory_examples: Sequence[str] = ()) -> List[WorkingObservationArchiveItem]`

## Internal functions

### `_bounded_argument_value(value: Any, *, depth: int = 0) -> Any`

Return a bounded JSON-shaped value suitable for existing arguments.

LLM output is untrusted.  Keep ordinary proposition qualifiers intact, but
avoid allowing a malformed response to smuggle an unbounded payload into a
canonical memory write.  The canonical model remains the final validator.

### `_empty_archive_items() -> list[WorkingObservationArchiveItem]`

### `_l1_format_instructions() -> str`

`@lru_cache(maxsize=1)`

### `_source_type_instructions(source_type: str, user_name: str, *, owner_neutral: bool = False) -> str`

Return source-type-specific guidance for the L1 archive extractor.

``owner_neutral`` keeps every rule but refers to the owner by role, so the
instruction prefix is byte-identical across accounts; the request context
still names the owner.

### `_rejection_feedback_block(rejected_memory_examples: Sequence[str]) -> str`

### `_owner_identity_intro(user_name: str, language_instruction: str) -> str`

The volatile block that restores owner identity next to a neutral prefix.

Kept out of the cached system prefix by design: it is the only place the
account owner's name (and per-account output language) appears, so the
instructions above it can be shared verbatim across accounts.

### `_build_l1_messages(user_name: str, source_type: str, text: str, format_instructions: str, language_instruction: str = '', rejected_memory_examples: Sequence[str] = (), *, owner_neutral: bool = False) -> list[ChatMessage]`

Build L1 extraction messages with source-type-aware system prompt.

``owner_neutral`` rewords the system prompt to refer to the owner by role and
moves the owner's name and output language into the volatile user message,
making the instruction prefix identical across accounts (and therefore
prefix-cacheable). Off returns the exact legacy wording and placement.

### `_content_from_response(response: object) -> str`

### `_with_deterministic_archive_ids(items: Sequence[WorkingObservationArchiveItem], uid: str, source_id: str, source_type: str) -> List[WorkingObservationArchiveItem]`

### `_bounded_archive_items(items: Sequence[WorkingObservationArchiveItem]) -> List[WorkingObservationArchiveItem]`

Preserve provider order while deduplicating within one attributed subject.

### `_persist_l1_archive_route_outcomes(*, uid: str, source_id: str, source_type: str, run_id: Optional[str], items: List[WorkingObservationArchiveItem], db_client: Any = None) -> None`

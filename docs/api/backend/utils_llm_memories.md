# `utils.llm.memories`

<small>`utils/llm/memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/memories.py)</small>

**`LEGACY_TO_NEW_CATEGORY`** = `{'auto': MemoryCategory.system, 'core': MemoryCategory.system, 'hobbies': MemoryCategory.system, 'lifestyle': MemoryCate`

**`_MEMORY_LOG_EXTRACT_SYSTEM_PROMPT`** = `'You convert memory-log exports into concise durable user memories.\nOutput only structured data matching the format ins`

**`_MEMORY_LOG_EXTRACT_USER_PROMPT`** = `'SOURCE: {text_source}\nEXISTING MEMORIES (do not repeat facts already covered, including reworded/aliased variants):\n{`


## class `ExtractedMemory(BaseModel)`

- **`content`** = `str`
- **`category`** = `MemoryCategory`
- **`tags`** = `List[str]`
- **`headline`** = `Optional[str]`

### `set_category_default_on_error(cls, v: object) -> MemoryCategory | str`

`@field_validator('category', mode='before')` `@classmethod`

### `to_memory(self) -> Memory`

## class `Memories(BaseModel)`

- **`facts`** = `List[ExtractedMemory]`

### `to_memories(self) -> List[Memory]`

## class `HighRecallMemories(BaseModel)`

- **`facts`** = `List[Memory]`

## class `CanonicalL1MemoryCandidate(BaseModel)`

Transient broad-capture candidate for canonical Short-term intake.

- **`content`** = `str`
- **`archive_class`** = `L1MemoryArchiveClass`
- **`evidence_quotes`** = `List[str]`
- **`source_refs`** = `List[Dict[str, Any]]`
- **`source_id`** = `Optional[str]`
- **`source_type`** = `str`
- **`source_signal`** = `str`
- **`lineage_id`** = `Optional[str]`
- **`independence_group`** = `Optional[str]`
- **`attribution`** = `Optional[Literal['unknown', 'assistant', 'inferred', 'third_party', 'screen', 'user_spoken', 'user_written']]`
- **`speaker_label`** = `Optional[str]`
- **`speaker_scope`** = `str`
- **`about`** = `str`
- **`subject_scope`** = `Optional[str]`
- **`valid_to`** = `Optional[datetime]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`confidence`** = `str`
- **`risk_flags`** = `List[str]`

## class `MemoriesByTexts(BaseModel)`

- **`facts`** = `List[ExtractedMemory]`

### `to_memories(self) -> List[Memory]`

## class `MemoryLogExtraction(BaseModel)`

- **`memories`** = `List[str]`
- **`profile`** = `str`

## class `Learnings(BaseModel)`

- **`result`** = `List[str]`

## Functions

### `extract_canonical_l1_memory_candidates(uid: str, source_id: str, segments: List[TranscriptSegment], *, user_name: Optional[str] = None, language: Optional[str] = None, strict: bool = False, prompt_prefix: Optional[ConversationPromptPrefix] = None, rejected_memory_examples: Sequence[str] = ()) -> List[CanonicalL1MemoryCandidate]`

Run the broad, source-aware L1 extractor without persisting archive routes.

Canonical conversation intake owns the resulting lifecycle write. The
existing L1 archive schema is only the structured LLM boundary here; these
transient values are translated into Short-term canonical items by the
caller.

### `new_memories_extractor(uid: str, segments: List[TranscriptSegment], user_name: Optional[str] = None, memories_str: Optional[str] = None, language: Optional[str] = None, content_date: Optional[str] = None, high_recall: bool = False) -> List[Memory]`

### `extract_memory_log_from_text(uid: str, text: str, *, text_source: str = 'memory_log', existing_memories: Optional[List[str]] = None) -> Optional[MemoryLogExtraction]`

Return-only memory-log extraction through the managed memories feature (OpenRouter Luna).

Desktop onboarding/import should call this (or POST /v1/memories/extract) instead of
inventing memories via Anthropic Haiku chat completions.

### `extract_memories_from_text(uid: str, text: str, text_source: str, user_name: Optional[str] = None, memories_str: Optional[str] = None, language: Optional[str] = None, content_date: Optional[str] = None, *, strict: bool = False, llm: Optional[Any] = None, known_spellings: str = '') -> List[Memory]`

Extract memories from external integration text sources like email, posts, messages

### `new_learnings_extractor(uid: str, segments: List[TranscriptSegment], user_name: Optional[str] = None, learnings_str: Optional[str] = None, language: Optional[str] = None) -> List[Memory]`

### `identify_category_for_memory(memory: str) -> MemoryCategory`

Identify the category for an externally-provided memory.
Used when memories come from MCP or developer API where we don't know
if it's a fact about the user (system) or external insight (interesting).

Args:
    memory: The memory content to categorize

Returns:
    MemoryCategory.system or MemoryCategory.interesting

## Internal functions

### `_scoped_claim_arguments(value: Any, *, basis: Optional[str] = None) -> Dict[str, Any]`

Normalize existing proposition arguments at the LLM boundary.

The implementation lives with the working-observation extractor to keep
one contract for both conversation intake and daily reconciliation.  The
lazy import preserves the lightweight import path used by API tests that
stub the extractor dependencies.

### `_get_language_instruction(uid: str, language: Optional[str] = None) -> str`

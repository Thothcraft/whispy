# `utils.llm.conversation_processing`

<small>`utils/llm/conversation_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/conversation_processing.py)</small>

**`GPT56_EXPLICIT_CACHE_OPTIONS`** = `EXPLICIT_CACHE_OPTIONS`

**`CONVERSATION_NOTES_CACHE_KEY`** = `'omi-conversation-notes-v1'`

**`APP_RESULT_CACHE_NAMESPACE`** = `'omi-app-result-v1'`

**`GPT56_CACHE_MINIMUM_TOKENS`** = `EXPLICIT_CACHE_MINIMUM_TOKENS`

**`CONVERSATION_STRUCTURE_TIMEOUT_SECONDS`** = `FOREGROUND_REQUEST_TIMEOUT_SECONDS`

**`NOTES_LOOP_DEADLINE_SECONDS`** = `3 * CONVERSATION_STRUCTURE_TIMEOUT_SECONDS`

**`_NOTES_TIER_MIN_WORDS`** = `1500`

**`_NOTES_TIER_MIN_SCREEN_FRAMES`** = `5`

**`_JSON_STRING_CLOSER_FOLLOWERS`** = `',}]:"'`

**`SUMMARY_WITH_PROMPT_TIMEOUT_SECONDS`** = `FOREGROUND_REQUEST_TIMEOUT_SECONDS`


## class `SpeakerIdMatch(BaseModel)`

- **`speaker_id`** = `int`

## class `BestAppSelection(BaseModel)`

- **`app_id`** = `str`

## class `SummaryProviderError(Exception)`

The summary provider failed on its own account, so no summary exists to return.

Classified here, at the call that owns the provider, so the caller only has to decide how to
report it. ``timed_out`` separates a deadline from an upstream 5xx.

### `__init__(self, message: str, *, timed_out: bool) -> None`

## Functions

### `should_discard_conversation(transcript: str, photos: Optional[List[ConversationPhoto]] = None, duration_seconds: Optional[float] = None, *, trusted_wake_word_markers: bool = False, on_error: Optional[Callable[[Exception], None]] = None, neighbor_gap_seconds: Optional[float] = None, neighbor_position: Optional[str] = None) -> bool`

Model tier of the relevance decision (utils/conversations/relevance.py).

Fails open to keep; ``on_error`` lets the caller record that it did. A
neighbor (a kept conversation within the boundary gap) is described by its
gap and position only; none of its content enters the prompt.

### `agentic_notes_payload(**kwargs: Any) -> Optional[dict[str, Any]]`

Agentic notes seam; None keeps the one-shot path.

### `notes_mount() -> Mount`

### `get_conversation_notes(prefix: ConversationPromptPrefix, *, uid: Optional[str] = None, open_loop_out: Optional[dict[str, Any]] = None, **kwargs: Any) -> Structured`

### `get_app_result(transcript: str, photos: List[ConversationPhoto], app: App, language_code: str = 'en', prompt_prefix: Optional[ConversationPromptPrefix] = None) -> str`

### `select_best_app_for_conversation(conversation: Conversation, apps: List[App]) -> Optional[App]`

Select the best app for the given conversation based on its structured content
and the specific task/outcome each app provides.

### `generate_summary_with_prompt(conversation_text: str, prompt: str, language_code: str = 'en') -> str`

## Internal functions

### `_gpt56_cacheable_system_message(content: str, *, cache_enabled: bool, formatted: bool) -> Any`

Build the static-prefix system message.

Pre-formatted instructions (gateway mode) are always a concrete message:
ChatPromptTemplate would otherwise parse the literal JSON braces in the
parser schema as template variables and fail before the LLM call. The
breakpoint is added only when the explicit-cache path will actually pay
for a cache write; explicit mode without a breakpoint is the unique-prompt
opt-out from billable cache writes.

### `_has_gpt56_cacheable_static_prefix(content: str) -> bool`

Use the model-family tokenizer as a conservative preflight for a cache write.

### `_word_count(text: str) -> int`

### `_content_str(response: Any) -> str`

### `_coerce_structured(response: Structured | StructuredExtraction) -> Structured`

### `_gpt56_explicit_cache_enabled() -> bool`

### `_notes_tier_escalation_enabled() -> bool`

Default off. Unset, blank, and unknown values stay off.

### `_shaped_notes_tier(words: int, screen_count: int) -> tuple[bool, str]`

### `_record_shaped_notes_tier(escalated: bool, reason: str, words: int, screen_count: int) -> None`

### `_escape_interior_json_quotes(text: str) -> str`

Escape double quotes that sit inside JSON strings.

Notes completions quote a phrase without backslashes (`asked "what fish?"`).
JsonOutputParser raises OutputParserException from langchain json.py, and the
conversation never gets a summary. Valid JSON is returned unchanged.

### `_parse_notes_model_output(parser: PydanticOutputParser, content: str) -> Any`

### `_notes_output_schema(uid: Optional[str], *, agent: bool = False) -> type[Any]`

The one-shot parser target: v2/legacy arm, plus open-loop fields when enabled.

Open-loop extraction rides a flag-gated subclass so the switch-off prompt
bytes (format instructions render this schema) and the agentic submit tool
stay byte-identical to the pre-feature contract.

### `_get_shaped_conversation_notes(prefix: ConversationPromptPrefix, *, uid: Optional[str] = None, open_loop_out: Optional[dict[str, Any]] = None, **kwargs: Any) -> Structured`

`@observe_notes`

### `_finish_shaped_notes(structured: Structured, prefix: ConversationPromptPrefix, rich_mode: bool, tz: Optional[str], *, uid: Optional[str] = None, words: int = 0, inputs: Optional[dict] = None) -> Structured`

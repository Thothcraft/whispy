# `utils.llm.chat`

<small>`utils/llm/chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/chat.py)</small>

**`_MAX_WORDS_HINT`** = `'Use a maximum of 3 words per item.'`

**`CURRENT_DATETIME_PLACEHOLDER`** = `'(see <current_datetime> in the latest user message)'`

**`_PLATFORM_CONTEXT_LINES`** = `{'windows': 'The user is using Omi on a Windows PC — when giving instructions or troubleshooting, give Windows-appropria`


## class `RequiresContext(BaseModel)`

- **`value`** = `bool`

## class `TopicsContext(BaseModel)`

- **`topics`** = `List[CategoryEnum]`

## class `DatesContext(BaseModel)`

- **`dates_range`** = `List[datetime]`

## class `IsAnOmiQuestion(BaseModel)`

- **`value`** = `bool`

## class `SummaryOutput(BaseModel)`

- **`summary`** = `str`

## class `ExtractedInformation(BaseModel)`

- **`people`** = `List[str]`
- **`topics`** = `List[str]`
- **`entities`** = `List[str]`
- **`dates`** = `List[str]`

## class `OutputQuestion(BaseModel)`

- **`question`** = `str`

## class `OutputMessage(BaseModel)`

- **`message`** = `str`

## Functions

### `resolve_app_display_name(app_id: str) -> Optional[str]`

App-record -> display name. Lives here, not in models/chat.py: this layer already owns
the database import, so the model stays free of it. Bound as a module (like users_db /
goals_db above) rather than `from database.apps import ...`, so suites that stub
database.apps can still import this module.

### `normalize_filter(value: str) -> str`

### `initial_chat_message(uid: str, plugin: Optional[App] = None, prev_messages_str: str = '') -> str`

### `requires_context(question: str) -> bool`

### `retrieve_is_an_omi_question(question: str) -> bool`

### `retrieve_context_dates_by_question(question: str, tz: str) -> List[datetime]`

### `chunk_extraction(segments: List[TranscriptSegment], topics: List[str], people: Optional[List[Person]] = None, user_name: Optional[str] = None) -> str`

### `answer_simple_message(uid: str, messages: List[Message], plugin: Optional[App] = None) -> str`

### `answer_simple_message_stream(uid: str, messages: List[Message], plugin: Optional[App] = None, callbacks: List[Any] = []) -> str`

### `answer_omi_question(messages: List[Message], context: str) -> str`

### `answer_omi_question_stream(messages: List[Message], context: str, callbacks: List[Any]) -> str`

### `get_user_timezone(uid: str) -> str`

Resolve the user's timezone, falling back to UTC when missing/invalid.

### `get_current_datetime_block(uid: str, tz: Optional[str] = None, location: Optional[str] = None) -> str`

Build the current-datetime block injected into the user turn.

Kept out of the cached system prefix so the cached bytes stay stable across requests
while the model still receives the live time. Mirrors the timezone resolution used by
_get_agentic_qa_prompt. Pass a pre-resolved ``tz`` to avoid a duplicate timezone lookup
when the caller already resolved it for the system prompt.

### `qa_rag(uid: str, question: str, context: str, plugin: Optional[App] = None, cited: Optional[bool] = False, messages: List[Message] = [], tz: Optional[str] = 'UTC') -> str`

### `qa_rag_stream(uid: str, question: str, context: str, plugin: Optional[App] = None, cited: Optional[bool] = False, messages: List[Message] = [], tz: Optional[str] = 'UTC', callbacks: List[Any] = []) -> str`

### `retrieve_memory_context_params(uid: str, transcript_segments: List[TranscriptSegment], person_ids: List[str]) -> List[str]`

### `obtain_emotional_message(uid: str, transcript_segments: List[TranscriptSegment], person_ids: List[str], context: str, emotion: str) -> str`

### `extract_question_from_conversation(messages: List[Message]) -> str`

### `retrieve_metadata_fields_from_transcript(uid: str, created_at: datetime, transcript_segment: List[dict[str, Any]], tz: str, photos: Optional[List[ConversationPhoto]] = None) -> dict[str, Any]`

### `retrieve_metadata_fields_from_structured(uid: str, created_at: datetime, structured: Any, tz: str) -> dict[str, Any]`

Extract vector filters from the canonical note, not a second raw-transcript pass.

### `retrieve_metadata_from_message(uid: str, created_at: datetime, message_text: str, tz: str, source_spec: Optional[str] = None) -> dict[str, Any]`

Extract metadata from messaging app content

### `retrieve_metadata_from_text(uid: str, created_at: datetime, text: str, tz: str, source_spec: Optional[str] = None) -> dict[str, Any]`

Extract metadata from generic text content

### `extract_question_from_transcript(uid: str, segments: List[TranscriptSegment]) -> str`

### `provide_advice_message(uid: str, segments: List[TranscriptSegment], context: str) -> str`

## Internal functions

### `_content_str(response: Any) -> str`

Extract string content from an LLM response (langchain content is typed as a union).

### `_get_answer_simple_message_prompt(uid: str, messages: List[Message], app: Optional[App] = None) -> str`

### `_get_answer_omi_question_prompt(messages: List[Message], context: str) -> str`

### `_get_qa_rag_prompt(uid: str, question: str, context: str, plugin: Optional[App] = None, cited: Optional[bool] = False, messages: List[Message] = [], tz: Optional[str] = 'UTC') -> str`

### `_get_platform_context_section(platform: Optional[str]) -> str`

Return a <user_platform> section for a recognized client platform, else ''.

Unknown or missing platform values return the empty string so the system prompt
stays byte-identical to the pre-platform behavior. The section is appended at the
very end of the prompt; platform is stable per client, so the Anthropic
cache_control prefix stays stable across requests from the same client.

### `_get_agentic_qa_prompt(uid: str, app: Optional[App] = None, messages: Optional[List[Message]] = None, context: Optional[PageContext] = None, tz: Optional[str] = None, platform: Optional[str] = None) -> str`

Build the system prompt for the agentic chat agent.

Uses LangSmith-controlled prompt template with dynamic variable injection.
Falls back to hardcoded prompt if LangSmith is unavailable.

The current datetime is intentionally NOT embedded here — it changes every request and
would invalidate the cache_control prefix. It is injected into the user turn instead
(see get_current_datetime_block); the prompt only carries a stable placeholder.

Args:
    uid: User ID
    app: Optional app/plugin for personalized behavior
    messages: Optional message history for file context
    context: Optional page context (type, id, title)
    platform: Optional `X-App-Platform` header value; recognized values append a
        platform-context section (see _get_platform_context_section), anything else
        leaves the prompt unchanged

Returns:
    System prompt string

### `_get_agentic_qa_prompt_fallback(variables: dict[str, Any]) -> str`

Fallback prompt template rendered with variables.
Used when LangSmith prompt fetching fails.

### `_process_extracted_metadata(uid: str, prompt: str, reference_date: str) -> dict[str, Any]`

Process the extracted metadata from any source

# `utils.llm.desktop_llm_stub`

<small>`utils/llm/desktop_llm_stub.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/desktop_llm_stub.py)</small>

Deterministic LLM responses for hermetic desktop E2E (OMI_LLM_STUB=1).

Ported from the retired Rust `llm_stub.rs` after the Python desktop-backend
cutover. Returns OpenAI-compatible JSON / SSE instead of calling upstream
providers, and echoes any ``[[MARKER:...]]`` token found in the latest user turn.

**`DEFAULT_ASSISTANT_TEXT`** = `'Hermetic LLM stub response.'`

**`EXACT_MEMORY_AGENT_REQUEST`** = `'Have an agent look through my memories today and surface one surprising insight.'`

**`FOLLOWUP_PROBE_TRIGGER`** = `'end with a grounded follow-up question'`

**`FOLLOWUP_PROBE_ANSWER`** = `'Priya flagged the storage migration in the Tuesday review.'`

**`FOLLOWUP_PROBE_QUESTION`** = `'What did Priya say about the storage migration?'`

**`_USER_MESSAGE_BOUNDARY`** = `'\n\n# User Message\n'`

**`_HARNESS_TOKEN_RE`** = `re.compile('(?:GAUNTLET|RESILIENCE)-[A-Z0-9_-]*')`

**`_MARKER_RE`** = `re.compile('\\[\\[MARKER:([^\\]]+)\\]\\]')`


## class `_TextDirective` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`text`** = `str`
- **`kind`** = `Literal['text']`

## class `_ToolCallDirective` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`arguments`** = `dict[str, Any]`
- **`kind`** = `Literal['tool_call']`

## Functions

### `llm_stub_flag_is_truthy(value: str) -> bool`

### `llm_stub_enabled(environ: Mapping[str, str] | None = None) -> bool`

### `extract_latest_user_text(body: Mapping[str, object]) -> str`

Marker tokens from the latest user turn only.

The desktop kernel wraps immutable context and the actual user input in one
adapter message. Historical turns in that projection are untrusted context —
route only on the canonical ``# User Message`` suffix when present.

### `harness_tokens(text: str) -> list[str]`

### `last_harness_token(body: Mapping[str, object], predicate) -> str | None`

### `exact_reply_token(user_text: str) -> str | None`

### `followup_probe_answer() -> str`

A grounded answer plus one follow-up tail, in the model's own wire shape.

The delimiter is imported from ``utils.chat_followup`` rather than repeated
so a change to the marker cannot leave the stub emitting the old one and the
flow silently asserting a chip that no longer appears.

### `quoted_title(user_text: str) -> str | None`

### `first_chunk_delay_ms(user_text: str) -> int`

### `memory_tool_arguments_for_date(day: str) -> dict[str, Any]`

### `today_memory_tool_arguments() -> dict[str, Any]`

### `extract_markers(text: str) -> list[str]`

### `stub_assistant_text(body: str) -> str`

### `response_after_tool(body: Mapping[str, object], name: str, result: str) -> str`

### `stub_directive(body: Mapping[str, object]) -> StubDirective`

### `text_completion_payload(text: str) -> dict[str, object]`

### `tool_call_completion_payload(name: str, arguments: Mapping[str, Any]) -> dict[str, object]`

### `text_stream_chunks(text: str) -> list[str]`

### `tool_call_stream_chunks(name: str, arguments: Mapping[str, Any]) -> list[str]`

### `stub_chat_completions_json(body: Mapping[str, object]) -> dict[str, object]`

### `async stub_chat_completions_stream(body: Mapping[str, object]) -> AsyncIterator[str]`

### `extract_latest_gemini_user_text(body_text: str) -> str`

### `gemini_json_payload(text: str) -> dict[str, object]`

### `gemini_stream_chunks(text: str) -> list[str]`

### `stub_gemini_proxy_json(body_text: str) -> dict[str, object]`

### `stub_gemini_proxy_stream_chunks(body_text: str) -> Sequence[str]`

## Internal functions

### `_message_text(content: object) -> str`

### `_messages(body: Mapping[str, object]) -> list[Mapping[str, object]]`

### `_latest_user_index(body: Mapping[str, object]) -> int | None`

### `_exposes_tool(body: Mapping[str, object], name: str) -> bool`

### `_latest_tool_result_after_user(body: Mapping[str, object]) -> tuple[str, str] | None`

### `_sse(payload: dict[str, object]) -> str`

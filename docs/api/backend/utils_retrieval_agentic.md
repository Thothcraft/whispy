# `utils.retrieval.agentic`

<small>`utils/retrieval/agentic.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/agentic.py)</small>

Agentic chat system with provider-specific streaming tool use.

This module implements a tool-calling agent that autonomously decides which tools
to use to gather context and answer user questions. Managed gateway traffic uses
the OpenAI-compatible chat-completions contract; direct specialist traffic keeps
Anthropic's native streaming contract.

**`AGENT_STREAM_SETUP_TIMEOUT_SECONDS`** = `_positive_timeout_from_env('AGENT_STREAM_SETUP_TIMEOUT_SECONDS', 25.0)`

**`AGENT_STREAM_FIRST_EVENT_TIMEOUT_SECONDS`** = `_positive_timeout_from_env('AGENT_STREAM_FIRST_EVENT_TIMEOUT_SECONDS', 25.0)`

**`AGENT_STREAM_PROGRESS_HEARTBEAT_SECONDS`** = `_positive_timeout_from_env('AGENT_STREAM_PROGRESS_HEARTBEAT_SECONDS', 20.0)`

**`AGENT_STREAM_MAX_DURATION_SECONDS`** = `_positive_timeout_from_env('AGENT_STREAM_MAX_DURATION_SECONDS', 150.0)`

**`AGENT_STREAM_CANCEL_GRACE_SECONDS`** = `_positive_timeout_from_env('AGENT_STREAM_CANCEL_GRACE_SECONDS', 2.0)`

**`AGENT_STREAM_PROVIDER_MIN_RETRY_HEADROOM_SECONDS`** = `_positive_timeout_from_env('AGENT_STREAM_PROVIDER_MIN_RETRY_HEADROOM_SECONDS', 45.0)`

**`AGENT_STREAM_PROVIDER_MAX_ATTEMPTS`** = `_positive_int_from_env('AGENT_STREAM_PROVIDER_MAX_ATTEMPTS', 3)`

**`AGENT_STREAM_PROVIDER_RETRY_BACKOFF_SECONDS`** = `_positive_timeout_from_env('AGENT_STREAM_PROVIDER_RETRY_BACKOFF_SECONDS', 1.0)`

**`AGENT_TOOL_TURN_CONCURRENCY`** = `_positive_int_from_env('AGENT_TOOL_TURN_CONCURRENCY', 8)`

**`_COLLECTED_CONTEXT_TOOL_STUB`** = `'Relevant conversations are already collected. Answer the user from that context without calling this tool again.'`

**`AGENT_STREAM_PROGRESS_HEARTBEAT`** = `'Still working…'`

**`AGENT_STREAM_SETUP_PROGRESS`** = `'Preparing response…'`

**`AGENT_STREAM_TIMEOUT_MESSAGE`** = `'The response took too long. Please try again.'`

**`AGENT_STREAM_FAILURE_MESSAGE`** = `'Unable to complete the response. Please try again.'`

**`FILE_CHAT_GATEWAY_BLOCKED_MESSAGE`** = `"File chat isn't available right now. Try again without attachments, or try again later."`

**`AGENT_REFUSAL_MESSAGE`** = `"I can't help with that one. Try asking me something else."`

**`AGENT_EMPTY_ANSWER_MESSAGE`** = `"I wasn't able to put a response together for that. Please try again."`

**`CORE_TOOLS`** = `[get_conversations_tool, search_conversations_tool, get_memories_tool, search_memories_tool, get_action_items_tool, crea`

**`STANDARD_TOOL_NAMES`** = `{t.name for t in CORE_TOOLS} | set(DEVICE_TOOL_NAMES)`

**`TOOL_SEARCH_TOOL`** = `{'type': 'tool_search_tool_regex_20251119', 'name': 'tool_search_tool_regex'}`

**`_MEMORY_RETRIEVAL_TOOLS`** = `frozenset({'get_memories_tool', 'search_memories_tool'})`

**`_CONTINUATION_REQUESTS`** = `frozenset({'carry on', 'continue', 'continue from where you left off please', 'continue please', 'continue where you lef`

**`_CONTINUATION_CONTRACT`** = `'<continuation_request>\nResume the immediately preceding assistant response at its exact endpoint. Treat\nthat response`


## class `_PerplexityWebSearchToolProxy` *(internal)*

Lazy adapter for the gateway-only web-search function tool.

Agentic unit tests intentionally load this module with a minimal LangChain
stub. Avoid importing the optional Perplexity tool module at import time,
while retaining the real LangChain tool and gateway implementation when a
managed request actually executes it.

- **`name`** = `'perplexity_web_search_tool'`
- **`description`** = `'Search the web for current information using Perplexity AI.'`

### `args_schema(self)`

`@property`

### `async ainvoke(self, tool_input, config = None)`

## class `AsyncStreamingCallback(BaseCallbackHandler)`

Callback for streaming LLM responses with data and thought prefixes.

### `__init__(self)`

### `async put_data(self, text)`

### `async put_thought(self, text, app_id: Optional[str] = None)`

### `async put_memory_action(self, action: str)`

### `put_thought_nowait(self, text, app_id: Optional[str] = None)`

### `put_data_nowait(self, text)`

### `async put_device_tool_request(self, request: dict)`

Ask the client to run a tool that only exists on their device.

Emitted on the stream that is already open for this turn, so the turn
stays live while the user answers instead of being suspended and resumed.
Base64 keeps arbitrary message text off the line-delimited SSE grammar.

### `async end(self)`

### `end_nowait(self)`

### `async on_llm_new_token(self, token: str, **_kwargs) -> None`

Bridge LangChain streaming callbacks for persona chat.

### `async on_llm_end(self, _response, **_kwargs) -> None`

Always terminate the persona callback queue on normal completion.

### `async on_llm_error(self, _error: Exception, **_kwargs) -> None`

Terminate the persona callback queue without exposing provider details.

**Internal methods**

### `_put_nowait_threadsafe(self, value: str | None) -> None`

Queue a synchronous callback value on the loop that owns the response.

## class `_ShadowCallback` *(internal)*

No queue, SSE sink, persistence sink, or device delivery channel.

### `async put_data(self, text)`

### `async end(self)`

## Functions

### `get_tool_display_name(tool_name: str, tool_obj: Optional[Any] = None) -> str`

Convert tool name to user-friendly display name.

### `async execute_independent_tool_calls(tool_calls: list, *, name_of, input_of, id_of, tool_registry: dict, configurable: dict, safety_guard: AgentSafetyGuard, callback: 'AsyncStreamingCallback', full_response: list, result_factory) -> list | None`

Validate sequentially, run independent tools concurrently, preserve order.

Returns the provider-shaped tool results, or ``None`` when a hard safety
limit ended the stream. ``CollectedContextReady`` stubs remaining calls so
the model can answer from already-collected conversations.

### `async get_mobile_city(uid: str, platform: Optional[str]) -> Optional[str]`

### `async put_answer_text(callback: AsyncStreamingCallback, full_response: list, text: str) -> None`

Stream text to the client and record it as part of the answer.

``put_data`` alone reaches only the live stream; the persisted reply and the terminal
``done:`` frame are built from ``full_response``, so text that skips it is overwritten by
the router's canned error when the turn ends.

### `async put_outcome_text(callback: AsyncStreamingCallback, full_response: list, text: str) -> None`

Record backend-authored text that ends the turn, voiding any follow-up tail.

A model can emit its closing-question marker and still leave tool calls to run. If the turn
then ends on a safety limit or an error, the parser would split the answer at that marker and
drop this message with the rest of the tail — the user would be left with the partial answer
and no reason for it. Backend outcome text supersedes the tail: the marker is removed, so this
message stays in the persisted answer and the failed turn offers no chip. ``full_response`` is
rebuilt when that happens, so no caller may hold an index into it across this call.

### `async end_with_answer_guarantee(callback: AsyncStreamingCallback, full_response: list, provider: str) -> Optional[str]`

Close the stream, guaranteeing the turn left the user something to read.

Either loop can run to completion without the model emitting any text: a content filter, an
empty completion, or a tool-only iteration with nothing to say. ``full_response`` is what the
router persists and renders, so returning here silently hands the user a blank answer and
records the turn as a success. Report it as the failure it is instead.

### `openai_content_text(content: Any) -> str`

Extract text from an OpenAI-compatible message or message chunk.

### `openai_tool_calls(chunks: list[Any]) -> list[dict]`

Collect complete tool calls from streamed OpenAI-compatible chunks.

### `async next_stream_chunk(callback: AsyncStreamingCallback, task: asyncio.Task, timeout_seconds: float) -> str | None`

Return the next callback chunk while supervising the producer task.

The callback queue is not a completion primitive: an uncaught producer
error can leave it empty forever. Race the queue receive against the
producer so unexpected completion is surfaced immediately, and bound an
otherwise silent dependency stall below the client/proxy deadline.

### `async cancel_stream_task(task: asyncio.Task) -> None`

Request cancellation without letting a non-cooperative dependency hold the SSE open.

### `async execute_agentic_chat_stream(uid: str, messages: List[Message], app: Optional[App] = None, callback_data: dict = None, chat_session: Optional[ChatSession] = None, context: Optional[PageContext] = None, platform: Optional[str] = None, client_kind: Optional[ClientKind] = None, current_datetime_block: Optional[str] = None, tz: Optional[str] = None, setup_deadline_at: Optional[float] = None, device_tool_names: Optional[set] = None, shaped_invocation: bool = False) -> AsyncGenerator[str, None]`

`@_traceable(name='chat.openai.stream', run_type='chain')`

Execute an agentic chat interaction with streaming.

Yields formatted chunks with "data: ", "think: " or "tool: " prefixes.
``setup_deadline_at`` is an absolute loop-clock deadline shared with the
chat router so metadata + prompt/tool load use one setup budget.

## Internal functions

### `_positive_timeout_from_env(name: str, default: float) -> float`

Read a positive stream deadline at import time so invalid deploy config fails fast.

### `_positive_int_from_env(name: str, default: int) -> int`

Read a positive attempt count at import time so invalid deploy config fails fast.

### `_langchain_tool_parameters(lc_tool) -> tuple[str, str, dict]`

Shared name/description/JSON-schema extraction for both wire formats.

### `_langchain_tool_to_openai(lc_tool) -> dict`

Convert a LangChain @tool to the chat-completions function shape.

### `_langchain_tool_to_anthropic(lc_tool, defer_loading: bool = False) -> dict`

Leftover Anthropic Messages schema. Not the live chat-agent path.

### `_convert_tools(core_tools: list, app_tools: list = None) -> tuple`

Convert tools to the live OpenAI chat-completions function shape.

Anthropic server tools (``web_search``, ``tool_search_tool_regex``) are not
part of this contract. App tools are exposed directly so the model can call
them by name.

### `_collected_results_from_config(configurable: dict | None) -> Any`

### `_convert_anthropic_tools_to_openai(tool_schemas: list[dict]) -> list[dict]`

Convert function-shaped Anthropic tools to the chat-completions shape.

Anthropic's server-side ``web_search`` and ``tool_search_tool_regex`` entries
intentionally have no ``input_schema``. They are not part of the OpenAI
contract, so filtering them here keeps the managed lane from receiving an
invalid tool definition. App tools are already present in ``tool_schemas``
and are exposed directly instead of relying on Anthropic tool discovery.

### `_finish_memory_retrieval(attempt: ClientJourneyAttempt, result: str) -> None`

### `async _execute_tool(tool_name: str, tool_input: dict, registry: dict, configurable: dict) -> str`

`@_traceable(name='chat.tool_execution', run_type='tool')`

Execute a LangChain tool by name, injecting RunnableConfig.

### `_extract_app_id(tool_name: str) -> Optional[str]`

Extract app_id from an app tool name (format: appid_toolname).

### `async _emit_calendar_status(callback: AsyncStreamingCallback, tool_name: str, output: str)`

Emit calendar-specific completion status messages.

### `_is_explicit_continuation_request(text: str) -> bool`

Match only short, unambiguous commands that refer to the prior answer.

### `_with_continuation_contract(messages: list) -> list`

Annotate a bare continuation turn when it directly follows an answer.

A plain ``Continue`` previously reached the model as ordinary user text. On
long, multipart answers that left the model free to reinterpret the original
request and start again. Keep the user's text intact, but add a narrow resume
contract only when the immediately preceding provider turn is a non-empty
assistant answer. More specific requests continue through unchanged.

### `_messages_to_anthropic(messages: List[Message]) -> list`

Convert chat messages to Anthropic API format.

### `_inject_current_datetime(anthropic_messages: list, datetime_block: str) -> list`

Prepend the current-datetime block to the latest user turn.

The datetime changes every request, so it is kept out of the cache_control system
prefix (which must stay byte-identical for prompt-cache hits) and delivered here in the
user turn instead. Handles both string content (prepended as text) and list/multimodal
content (prepended as a leading text block). Falls back to appending a new user message
only if there is no user turn to attach it to.

### `_has_answer(full_response: list) -> bool`

Whether anything the router would render as an answer has been delivered.

List truthiness is not the same question. A stream can emit the inter-iteration separator or
a whitespace-only delta and then fail, which leaves ``full_response`` non-empty while the
persisted reply is still blank to the reader.

### `_refusal_category(response: Any) -> str`

Name the policy category behind a refusal, for logs only.

``stop_details`` is populated only alongside ``stop_reason == "refusal"`` and is absent on
older provider versions, so every level is optional. The category is a fixed provider enum
and carries none of the request content.

### `async _run_anthropic_agent_stream(system_prompt: str, messages: list, tool_schemas: list, tool_registry: dict, callback: AsyncStreamingCallback, full_response: list, safety_guard: AgentSafetyGuard, configurable: dict) -> Optional[str]`

Run the Anthropic tool-use loop with streaming.

This replaces LangGraph's create_react_agent + astream_events with a simple
while loop that calls Anthropic's messages API, executes any tool calls,
and feeds results back until the model stops requesting tools.

Returns ``None`` when the loop finished on its own terms, or a short failure reason when it
gave up on the provider.

### `_normalize_openai_tool_call(raw_call: dict, index: int) -> dict`

Normalize LangChain/OpenAI tool-call variants to one internal shape.

### `async _run_openai_agent_stream(system_prompt: str, messages: list, tool_schemas: list, tool_registry: dict, callback: AsyncStreamingCallback, full_response: list, safety_guard: AgentSafetyGuard, configurable: dict) -> Optional[str]`

Run the managed agent loop through the OpenAI chat-completions contract.

### `async _run_routed_chat_stream(system_prompt, messages, tool_schemas, tool_registry, callback, full_response, safety_guard, configurable) -> Optional[str]`

### `_consume_agent_task_exception(task: asyncio.Task) -> None`

Consume a detached task result without logging raw provider data.

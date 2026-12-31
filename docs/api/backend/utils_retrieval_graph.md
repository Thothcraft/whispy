# `utils.retrieval.graph`

<small>`utils/retrieval/graph.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/graph.py)</small>

Chat routing — dispatches every turn to the agentic path.

Replaces the previous LangGraph state machine with a simple async router.
Claude decides implicitly whether to use tools, eliminating the need for
the requires_context() LLM classification call.

## Functions

### `async execute_persona_chat_stream(uid: str, messages: List[Message], app: App, cited: Optional[bool] = False, callback_data: Optional[Dict[str, Any]] = None, chat_session: Optional[ChatSession] = None, current_datetime_block: Optional[str] = None) -> AsyncGenerator[Optional[str], None]`

Handle streaming chat responses for persona-type apps.

### `async execute_chat_stream(uid: str, messages: List[Message], app: Optional[App] = None, cited: Optional[bool] = False, callback_data: Optional[Dict[str, Any]] = None, chat_session: Optional[ChatSession] = None, context: Optional[PageContext] = None, platform: Optional[str] = None, client_kind: Optional[ClientKind] = None, client_tz: Optional[str] = None, device_tool_names: Optional[set] = None, shaped_invocation: bool = False) -> AsyncGenerator[Optional[str], None]`

Route chat requests to the agentic chat handler.

All selected apps (chat and persona capable) run through the same agentic
stream; the selected app's personality text is applied inside the shared
system prompt rather than replacing it.

### `execute_graph_chat(uid: str, messages: List[Message], app: Optional[App] = None, cited: Optional[bool] = False) -> Tuple[str, bool, List[Conversation]]`

Synchronous chat execution (backward compatibility).

Runs the streaming chat and collects the result.

## Internal functions

### `async _current_prompt_metadata(uid: str, platform: Optional[str], client_tz: Optional[str] = None) -> tuple[str, str]`

### `_with_prompt_metadata(text: str, metadata: str) -> str`

### `async _drain_chat_callback(callback: AsyncStreamingCallback, task: asyncio.Task, *, route: str) -> AsyncGenerator[str | None, None]`

Drain a callback queue without allowing its producer to strand an SSE response.

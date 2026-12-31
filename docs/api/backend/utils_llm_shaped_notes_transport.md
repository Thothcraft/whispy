# `utils.llm.shaped_notes_transport`

<small>`utils/llm/shaped_notes_transport.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/shaped_notes_transport.py)</small>

Own the async transport used by notes' short-lived worker event loop.

## Functions

### `async isolated_notes_model(model: BaseChatModel) -> AsyncIterator[BaseChatModel]`

`@asynccontextmanager`

Copy model configuration, never reuse/mutate its cached async connection pool.

Notes enters asyncio.run from its existing synchronous processing worker.
A cached SDK pool can otherwise retain sockets bound to an already-closed
loop. The clone preserves the gateway subclass, callbacks and request-time
attribution, and closes its own transport before that worker loop exits.
OpenAI-compatible lanes (managed gateway and OpenAI/Gemini/OpenRouter BYOK)
clone the OpenAI client. Anthropic BYOK is a ``ChatAnthropic`` and needs
the same loop-local client, or conversation notes die as HTTP 500.

## Internal functions

### `_anthropic_client_params(model: ChatAnthropic) -> dict[str, Any]`

Public-field copy of ChatAnthropic's async client settings.

The library keeps the same mapping on a protected cached property.
Notes must not read that name: pyright treats it as private, and the
cached client underneath it is the loop-bound pool this helper replaces.

### `_isolated_anthropic(model: ChatAnthropic, transport: httpx.AsyncClient) -> ChatAnthropic`

Copy a BYOK Anthropic model onto a loop-local HTTP client.

``ChatAnthropic`` caches one process-wide async httpx pool. Notes calls
``asyncio.run`` once per conversation, so reusing that pool binds sockets
to a loop that has already closed. ``cached_property`` has no setter; the
copy's instance dict is the override, and the cached model is left untouched.

### `async _recap_request(request: httpx.Request) -> None`

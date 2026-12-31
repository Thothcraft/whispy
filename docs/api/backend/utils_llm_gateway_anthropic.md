# `utils.llm.gateway_anthropic`

<small>`utils/llm/gateway_anthropic.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/gateway_anthropic.py)</small>

Gateway-only Anthropic Messages client.

**`_CHAT_AGENT_FEATURE`** = `'chat_agent'`

**`_GATEWAY_CLIENT_CACHE_MAX_SIZE`** = `256`

**`_GATEWAY_CLIENT_CACHE_TTL_SECONDS`** = `3600`

**`_REQUEST_ID_HEADER`** = `'X-Omi-Request-ID'`


## class `LlmGatewayUnavailableError(RuntimeError)`

The gateway could not accept or complete an Anthropic Messages request.

## class `_GatewayAnthropicClient` *(internal)*

Proxy AsyncAnthropic that routes messages.* through the gateway and fails closed.

### `__init__(self, *, gateway_client: anthropic.AsyncAnthropic, credential_source: str) -> None`

### `__getattr__(self, name: str)`

## class `_GatewayAnthropicMessages` *(internal)*

### `__init__(self, *, gateway_messages: Any, credential_source: str) -> None`

### `stream(self, **kwargs: Any) -> '_GatewayAnthropicStream'`

### `async create(self, **kwargs: Any) -> Any`

## class `_GatewayAnthropicStream` *(internal)*

### `__init__(self, *, gateway_messages: Any, gateway_kwargs: dict[str, Any], credential_source: str) -> None`

### `async __aenter__(self)`

### `async __aexit__(self, exc_type: Any, exc: Any, tb: Any) -> Any`

### `__aiter__(self) -> Any`

### `async get_final_message(self) -> Any`

### `async __anext__(self) -> Any`

**Internal methods**

### `async _close_failed_gateway_stream(self, *, error: BaseException | None) -> None`

### `_observe_gateway_first_byte(self, outcome: str) -> None`

### `_should_record_terminal(self) -> bool`

### `_record_terminal(self, *, outcome: str, reason: str) -> None`

## Functions

### `get_gateway_anthropic_client(*, byok_api_key: str | None = None) -> '_GatewayAnthropicClient'`

## Internal functions

### `_gateway_request_headers(existing: object) -> dict[str, str]`

### `_get_or_create_gateway_anthropic_client(*, byok_api_key: str | None = None) -> anthropic.AsyncAnthropic`

### `_record_gateway_unavailable(*, request_id: str, reason: str, credential_source: str) -> None`

### `_is_cancelled_exception_type(exc_type: Any) -> bool`

### `_set_request_id(kwargs: dict[str, Any]) -> str`

### `_fallback_reason(exc: BaseException) -> str`

### `_gateway_error_reason(exc: BaseException) -> str`

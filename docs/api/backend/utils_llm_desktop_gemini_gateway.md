# `utils.llm.desktop_gemini_gateway`

<small>`utils/llm/desktop_gemini_gateway.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/desktop_gemini_gateway.py)</small>

Gemini-wire compatibility for reserved-only desktop generation.

The BFF retains auth, paywalls, metering and limits. Company-paid Gemini aliases
select gateway desktop lanes with an active dedicated reservation or Luna
fallback. Explicit Luna requests use the Luna lane; embeddings retain their own
contract. BYOK Gemini keeps direct AI Studio with the user's requested model.

**`DESKTOP_GATEWAY_FEATURE`** = `'desktop_proactivity'`

**`DESKTOP_GATEWAY_TIMEOUT_SECONDS`** = `75.0`

**`_MAX_OUTPUT_TOKENS`** = `8192`

**`_DEFAULT_THINKING_BUDGET`** = `1024`

**`_MAX_CONTENT_ITEMS`** = `128`

**`_MAX_CONTENT_PARTS`** = `512`

**`_MAX_INLINE_MEDIA_PARTS`** = `16`

**`_GATEWAY_ACTIONS`** = `frozenset({'generateContent', 'streamGenerateContent', 'embedContent', 'batchEmbedContents'})`

**`_DESKTOP_LUNA_LANE_ID`** = `'omi:auto:desktop-luna'`

**`_MAX_BATCH_EMBED_REQUESTS`** = `100`

**`_GEMINI_SCHEMA_TYPES`** = `{'ARRAY': 'array', 'BOOLEAN': 'boolean', 'INTEGER': 'integer', 'NUMBER': 'number', 'OBJECT': 'object', 'STRING': 'string`

**`_OPENAI_TO_GEMINI_FINISH_REASON`** = `{'stop': 'STOP', 'length': 'MAX_TOKENS', 'content_filter': 'SAFETY', 'tool_calls': 'STOP'}`


## class `DesktopGeminiGatewayError(Exception)`

The gateway hop failed; the proxy maps this to its error envelope.

### `__init__(self, *, status_code: int, code: str, message: str) -> None`

## class `GatewayChatResult`

A translated gateway chat response in Gemini wire shape.

Decorators: `dataclass(frozen=True)`

- **`gemini_payload`** = `Mapping[str, Any]`

## class `GatewayEmbeddingResult`

Decorators: `dataclass(frozen=True)`

- **`values`** = `list[float]`

## class `GatewayBatchEmbeddingResult`

Decorators: `dataclass(frozen=True)`

- **`embeddings`** = `list[list[float]]`

## class `ProxyEnvelope`

Proxy-owned response helpers the gateway hop needs to answer in-shape.

routers/desktop_proxy.py stays the BFF; this bundle passes its response
envelope, disconnect handling, and timeout classification so the gateway
hop answers with the exact wire contract desktop clients already parse.

Decorators: `dataclass(frozen=True)`

- **`error_response`** = `Any`
- **`response_headers`** = `Any`
- **`stream_error_event`** = `Any`
- **`cancel_on_disconnect`** = `Any`
- **`timeout_phase`** = `Any`
- **`client_disconnected`** = `Any`
- **`provider_unavailable_retry_after`** = `int`
- **`stream_observation_factory`** = `Any`

## class `PayloadShape`

Decorators: `dataclass(frozen=True)`

- **`size_bucket`** = `str`
- **`content_parts_bucket`** = `str`
- **`inline_media_bucket`** = `str`

## Functions

### `desktop_gateway_actions() -> frozenset[str]`

Actions whose company-paid traffic can hop the gateway.

### `desktop_gateway_text_lane(model: str) -> str | None`

### `gemini_body_to_openai_chat(payload: Mapping[str, Any], *, lane_id: str, stream: bool) -> dict[str, Any]`

Translate a Gemini generateContent body into a gateway chat-completions request.

### `openai_completion_to_gemini(body: Mapping[str, Any], *, requested_model: str | None = None) -> dict[str, Any]`

Translate a gateway chat-completions response back into Gemini wire shape.

### `openai_sse_payload_to_gemini_event(payload: Mapping[str, Any], pending_tool_calls: dict[int, dict[str, Any]], *, requested_model: str | None = None) -> dict[str, Any] | None`

Translate one OpenAI SSE data payload into one Gemini SSE event.

Text deltas stream one Gemini event per chunk. Tool-call argument fragments
accumulate in ``pending_tool_calls`` keyed by tool index and are emitted as
a single functionCall part on the terminal chunk, matching Gemini's
whole-object functionCall semantics.

### `async gateway_desktop_chat(body: bytes, *, model: str, action: str, uid: str, request_id: str, product_lane: str, client_platform: str) -> GatewayChatResult`

Run a company-paid desktop generateContent request through the gateway.

### `async gateway_desktop_chat_stream(body: bytes, *, model: str, uid: str, request_id: str, product_lane: str, client_platform: str) -> AsyncIterator[bytes]`

Stream a company-paid desktop streamGenerateContent request through the gateway.

### `async gateway_desktop_embed_content(body: bytes, *, uid: str, request_id: str, product_lane: str, client_platform: str) -> GatewayEmbeddingResult`

Run a company-paid desktop embedContent request through the gateway embeddings lane.

### `async gateway_desktop_batch_embed_contents(body: bytes, *, uid: str, request_id: str, product_lane: str, client_platform: str) -> GatewayBatchEmbeddingResult`

Translate Gemini's homogeneous or mixed-metadata batch to gateway embeddings.

### `company_paid_via_gateway(model: str, action: str) -> bool`

Whether this request's model call hops the LLM gateway.

Company-paid text and single/batch embedding traffic always use the gateway.
Old Gemini model aliases retain direct AI Studio for explicit Gemini BYOK;
the explicit Luna alias always selects Omi-paid gateway routing.

### `async proxy_company_paid_via_gateway(request, body: bytes, *, model: str, action: str, streaming: bool, uid: str, telemetry, envelope: ProxyEnvelope)`

Company-paid hop through the LLM gateway; the desktop proxy stays the BFF.

## Internal functions

### `_normalize_gemini_schema(value: Mapping[str, Any]) -> dict[str, Any]`

Convert Gemini's uppercase types and ``nullable`` marker to JSON Schema.

### `_join_system_text(payload: Mapping[str, Any]) -> str | None`

### `_inline_data_to_image_part(part: Mapping[str, Any]) -> dict[str, Any]`

### `_gemini_parts_to_openai(parts: list[Any]) -> list[dict[str, Any]]`

### `_tool_call_id(name: str, ordinal: int) -> str`

### `_gemini_tools_to_openai(value: Any) -> list[dict[str, Any]] | None`

### `_gemini_tool_config_to_openai(value: Any) -> Any`

### `async _gateway_post(url: str, *, headers: dict[str, str], payload: Mapping[str, Any]) -> httpx.Response`

POST to the gateway under a wall-clock deadline.

``timeout=`` on the httpx call is only the idle gap between socket reads.
A trickled Vertex body resets that gap and will otherwise run until Cloud
Run closes the desktop request at its 300s limit.

### `_gateway_error(result: httpx.Response) -> DesktopGeminiGatewayError`

### `_desktop_gateway_headers(*, uid: str, request_id: str, product_lane: str, client_platform: str) -> dict[str, str]`

### `_embedding_text(payload: Mapping[str, Any]) -> str`

### `_batch_embedding_request_id(request_id: str, group_index: int) -> str`

### `async _gateway_embedding_vectors(texts: list[str], *, task_type: str | None, title: str | None, uid: str, request_id: str, product_lane: str, client_platform: str) -> list[list[float]]`

### `_gateway_error_response(error: DesktopGeminiGatewayError, telemetry, envelope: ProxyEnvelope)`

### `_as_nonnegative_int(value: Any) -> int | None`

### `_bucket(value: int, thresholds: tuple[tuple[int, str], ...], overflow: str) -> str`

### `_size_bucket(size: int) -> str`

### `_payload_shape(body: bytes) -> PayloadShape`

### `_sanitize(body: bytes, action: str, *, max_output_tokens: int = _MAX_OUTPUT_TOKENS) -> bytes`
